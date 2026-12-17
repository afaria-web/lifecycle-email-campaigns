#!/usr/bin/env python3
"""GEB-600: read or change the reply-to of one HubSpot marketing email (account 47947183).

Usage:
  python3 hubspot_reply_to.py get <emailId>                 read the live email (read-only)
  python3 hubspot_reply_to.py check <emailId>               compare draft and live (read-only)
  python3 hubspot_reply_to.py set <emailId> <replyTo>       direct update (HubSpot rejects it on published emails)
  python3 hubspot_reply_to.py publish-set <emailId> <replyTo>
        draft -> change only replyTo -> ask YES -> publish -> read back and compare

<emailId> is the content ID (the number in the HubSpot email URL, hs_origin_asset_id),
not the CRM object ID. The key is read from HUBSPOT_SERVICE_KEY and never printed.
publish-set stops before changing anything if a draft with other edits already exists.
A snapshot of the live email before the change is saved to ~/hubspot-reply-to-snapshots/
(outside the repo: it contains email content).
"""
import json, os, sys, urllib.request, urllib.error

HOST = "https://api.hubapi.com"
V3 = "/marketing/v3/emails"
V26 = "/marketing/emails/2026-09"
VOLATILE = {"updatedAt", "updated", "publishedAt", "publishDate", "publishedByName",
            "updatedById", "createdAt", "createdById", "currentState", "state", "stats",
            "archivedAt", "isPublished", "publishedAt", "lastUpdated"}

def call(method, path, body=None):
    key = os.environ.get("HUBSPOT_SERVICE_KEY")
    if not key:
        sys.exit("HUBSPOT_SERVICE_KEY is not set")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(HOST + path, data=data, method=method,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            raw = r.read().decode()
            return r.status, (json.loads(raw) if raw else None)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()

def call_either(method, suffix, eid, body=None):
    """Try the v3 path, then the 2026-09 path if v3 says 404."""
    s, r = call(method, f"{V3}/{eid}{suffix}", body)
    if s == 404:
        s2, r2 = call(method, f"{V26}/{eid}{suffix}", body)
        return s2, r2, V26
    return s, r, V3

def show(x):
    return json.dumps(x)[:600] if not isinstance(x, str) else x[:600]

def summary(e):
    return {k: e.get(k) for k in ("id", "name", "state", "from")}

def clean(v):
    """Drop null values so 'key: null' and 'key missing' compare equal."""
    if isinstance(v, dict):
        return {k: clean(x) for k, x in v.items() if x is not None}
    if isinstance(v, list):
        return [clean(x) for x in v]
    return v

# The draft read does not carry these internal ids (null in the draft on every email checked).
DRAFT_ONLY_GAPS = ("allEmailCampaignIds", "emailCampaignGroupId", "primaryEmailCampaignId")

def diff_keys(a, b, ignore=()):
    a, b = clean(a), clean(b)
    keys = (set(a) | set(b)) - VOLATILE - set(ignore)
    return sorted(k for k in keys if a.get(k) != b.get(k))

def short(v):
    t = json.dumps(v) if not isinstance(v, str) else v
    return t if len(t) <= 140 else t[:140] + "..."

def leaf_diffs(a, b, path, out=None, limit=25):
    """List the paths where two JSON values differ (at most `limit`)."""
    out = [] if out is None else out
    if len(out) >= limit:
        return out
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            leaf_diffs(a.get(k), b.get(k), f"{path}.{k}", out, limit)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            leaf_diffs(x, y, f"{path}[{i}]", out, limit)
    elif a != b:
        out.append((path, a, b))
    return out

def get_live(eid):
    s, r = call("GET", f"{V3}/{eid}")
    if s != 200 or not isinstance(r, dict):
        sys.exit(f"GET live failed: {s} {show(r)}")
    return r

def main():
    a = sys.argv
    if len(a) < 3 or a[1] not in ("get", "check", "set", "publish-set", "dump"):
        sys.exit(__doc__)
    cmd, eid = a[1], a[2]
    live = get_live(eid)
    print("LIVE:", show(summary(live)))
    if cmd == "get":
        return
    if cmd == "dump":
        base = os.path.expanduser(f"~/hubspot-reply-to-snapshots/{eid}")
        json.dump(live, open(base + "-live-now.json", "w"), indent=1)
        s, dr, _ = call_either("GET", "/draft", eid)
        json.dump(dr, open(base + "-draft-now.json", "w"), indent=1)
        print("Saved", base + "-live-now.json and -draft-now.json (draft status", s, ")")
        return
    if cmd == "set":
        frm = dict(live.get("from") or {}); frm["replyTo"] = a[3]
        s, r = call("PATCH", f"{V3}/{eid}", {"from": frm})
        print("PATCH:", s, show(r))
        return
    s, draft, base = call_either("GET", "/draft", eid)
    print("GET draft:", s, "(path " + base + ")" if s == 200 else show(draft))
    if s != 200 or not isinstance(draft, dict):
        sys.exit("Could not read the draft. Nothing changed.")
    d = diff_keys(live, draft, ignore=DRAFT_ONLY_GAPS)
    print("Fields where draft differs from live:", d if d else "none (no pending edits)")
    if cmd == "check":
        for k in d:
            for path, x, y in leaf_diffs(clean(live.get(k)), clean(draft.get(k)), k):
                print(f"  {path}\n    live : {short(x)}\n    draft: {short(y)}")
        return
    new = a[3]
    if d:
        # Allowed: a leftover draft from an earlier run that holds only our intended reply-to.
        lf, df = clean(live.get("from") or {}), clean(draft.get("from") or {})
        lf.pop("replyTo", None); rt0 = df.pop("replyTo", None)
        if d != ["from"] or lf != df or rt0 != new:
            sys.exit("STOP: a draft with other edits exists. Publishing would push them live. Nothing changed.")
        print("Draft holds only the intended reply-to (left from an earlier run). Continuing.")
    os.makedirs(os.path.expanduser("~/hubspot-reply-to-snapshots"), exist_ok=True)
    snap = os.path.expanduser(f"~/hubspot-reply-to-snapshots/{eid}-before.json")
    json.dump(live, open(snap, "w"), indent=1)
    print("Snapshot saved:", snap)
    frm = dict(live.get("from") or {}); frm["replyTo"] = new
    print(f"About to: set draft from.replyTo {live.get('from',{}).get('replyTo')} -> {new}, then PUBLISH email {eid} ({live.get('name')}).")
    if input("Type YES to continue: ").strip() != "YES":
        sys.exit("Cancelled. Nothing changed.")
    s, r, base = call_either("PATCH", "/draft", eid, {"from": frm})
    print("PATCH draft:", s, show(r) if s != 200 else "ok")
    if s != 200:
        sys.exit("Draft update failed. Nothing published.")
    s, d2, _ = call_either("GET", "/draft", eid)
    other = diff_keys(live, d2, ignore=("from",) + DRAFT_ONLY_GAPS) if isinstance(d2, dict) else ["unreadable"]
    rt = (d2.get("from") or {}).get("replyTo") if isinstance(d2, dict) else None
    print("Draft replyTo:", rt, "| other fields differing from live:", other if other else "none")
    if rt != new or other:
        sys.exit("STOP: draft is not exactly the intended change. Not published. (Draft remains; reset it with POST .../draft/reset.)")
    s, r, _ = call_either("POST", "/publish", eid)
    print("PUBLISH:", s, show(r) if s not in (200, 204) else "ok")
    after = get_live(eid)
    print("LIVE after:", show(summary(after)))
    changed = diff_keys(live, after, ignore=("from",))
    ok = (after.get("from") or {}).get("replyTo") == new
    print("Other fields that differ after publish:", changed if changed else "none")
    print("RESULT:", "changed" if ok else "NOT changed")

main()

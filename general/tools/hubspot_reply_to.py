#!/usr/bin/env python3
"""GEB-600: read or set the reply-to of one HubSpot marketing email (account 47947183).

Usage:
  python3 hubspot_reply_to.py get <emailId>
  python3 hubspot_reply_to.py set <emailId> <replyTo>

<emailId> is the content ID (the number in the HubSpot email URL, hs_origin_asset_id),
not the CRM object ID.
The key is read from the environment variable HUBSPOT_SERVICE_KEY. It is never printed.
`set` reads the email first, sends the same `from` block with only replyTo changed,
reads it back, and reports the HubSpot response as is (a rejection is shown, not hidden).
"""
import json, os, sys, urllib.request, urllib.error

BASE = "https://api.hubapi.com/marketing/v3/emails"

def call(method, email_id, body=None):
    key = os.environ.get("HUBSPOT_SERVICE_KEY")
    if not key:
        sys.exit("HUBSPOT_SERVICE_KEY is not set")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{BASE}/{email_id}", data=data, method=method,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()

def summary(email):
    return {k: email.get(k) for k in ("id", "name", "state", "from")}

def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("get", "set"):
        sys.exit(__doc__)
    cmd, eid = sys.argv[1], sys.argv[2]
    status, before = call("GET", eid)
    print("GET before:", status, json.dumps(summary(before) if isinstance(before, dict) else before))
    if cmd == "get" or not isinstance(before, dict):
        return
    new = sys.argv[3]
    frm = dict(before.get("from") or {})
    frm["replyTo"] = new
    status, resp = call("PATCH", eid, {"from": frm})
    print("PATCH:", status, json.dumps(summary(resp) if isinstance(resp, dict) else resp))
    status, after = call("GET", eid)
    print("GET after:", status, json.dumps(summary(after) if isinstance(after, dict) else after))
    ok = isinstance(after, dict) and (after.get("from") or {}).get("replyTo") == new
    print("RESULT:", "changed" if ok else "NOT changed")

main()

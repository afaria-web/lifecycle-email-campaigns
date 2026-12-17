# Email campaign changes: how HubSpot campaign changes are planned, made and recorded here

This folder is a git repo for the record around each HubSpot email campaign change: the plan, the approval, what was done and the proof it worked. HubSpot itself (account 47947183) stays in HubSpot.

Set up Dec 17, 2026, copying the process of `afaria-web/my-skills` (`/Users/afaria/claude-code/my-skills/CLAUDE.md`), from the handoff `handoff-local-folder-github-process-2026-12-17.md` in this folder. Read `email-campaign-changes-runbook.md` first; its current steps win over this file where they differ. The rules in `/Users/afaria/claude-code/lifecycle-ops/CLAUDE.md` still apply (Romil log, findings log, naming convention).

## Decisions (Andrea, Dec 17, 2026)

- Repo: new public GitHub repo, local root is this folder.
- Scope: new changes only. Existing `GEB-...` campaign folders in `/Users/afaria/claude-code/lifecycle-ops` stay where they are. A campaign gets a folder here the first time it has a change.
- Pull requests: for live changes only (publishing, turning on workflows, segment, property, list and contact changes, imports). Drafts are recorded in a change file without a pull request.
- Roles: see below.

## Roles

- **Control session** (the session that started "Email Campaigns_General Development and Updates"): reviews pull requests with Andrea, merges on her yes, tags. It doesn't make HubSpot changes.
- **"Email Campaigns_General Development and Updates"**: cross-campaign work (shared templates, process changes, fixes across campaigns).
- **Each campaign's Session 00** (from the `email-campaign-setup` skill): changes to its own campaign, recorded in this repo.

## Layout

```
<GEB-key>_<campaign name>/     one folder per campaign, named after its Jira Epic
  CHANGELOG.md                 one line per executed change
  changes/YYYY-MM-DD-<short-name>.md
general/                       cross-campaign changes, same layout
```

## Change file sections

1. **Plan**: what will change, where in HubSpot (page name, ID, link), why (Andrea's words), Jira key.
2. **Before**: what HubSpot showed before, read through the HubSpot connector.
3. **Approval**: Andrea's yes, quoted, with date (live changes only).
4. **Done**: what was changed, when, by which session.
5. **Verified**: what HubSpot shows after, and how it was checked.

## Flow

Live change:
1. Work on a branch in its own worktree: `git worktree add .claude/worktrees/<short-name> -b change/<short-name>`. Never edit the `main` checkout directly.
2. Write Plan and Before, commit, push, open a pull request.
3. Control session reviews with Andrea and merges on her yes.
4. Make the change in HubSpot. Log it in `/Users/afaria/claude-code/lifecycle-ops/hubspot-changes-romil/pending-changes.md` the same day.
5. Add Done and Verified and a `CHANGELOG.md` line on a new branch; pull request; merge on Andrea's yes.

Draft change: one branch with all five sections (Approval: "draft, no approval needed"), pull request, merge.

## Don't

- Don't commit secrets, tokens, contact lists or personal data: this repo is public.
- Don't push to `main` except merges Andrea approved.
- Don't merge, delete branches or rewrite history without Andrea's yes.

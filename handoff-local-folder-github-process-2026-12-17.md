# Handoff: local folder → GitHub process for HubSpot campaign changes

From: session "Custom skills: create, review, update" (folder `/Users/afaria/claude-code/my-skills`)
To: session "Email campaigns development" (folder `/Users/afaria/claude-code/lifecycle-ops/Email Campaigns_General Development and Updates`)
Date: Dec 17, 2026

## What Andrea wants

Use the same local folder → GitHub process that "Custom skills: create, review, update" set up for custom skills, but to **plan, execute and log changes to HubSpot email campaigns**. Goal, in Andrea's words for the skills setup (Dec 16, 2026): "a replicable process to create, change, test and evaluate skills, with history control and Cloud (GitHub) storage". Here the same goal applies to campaign changes.

## The model to copy (built Dec 16, 2026, checked in that session)

Repo `afaria-web/my-skills`, local folder `/Users/afaria/claude-code/my-skills`. Read these files there as the reference:

- `CLAUDE.md`: roles, folder layout, change flow, version rules
- `skills-dev-runbook.md`: the four process steps Andrea approved and logged
- `README.md`: index of what's in the repo
- `.gitignore`: `.DS_Store`, `*.zip`, `*-workspace/`
- `<skill>/CHANGELOG.md`: one entry per version

How it works:

1. One control session holds the process, reviews and merges. It doesn't do the work itself.
2. One nested session per unit of work (there: per skill), each in its own git worktree and branch.
3. Every change goes through a pull request: the nested session commits and opens it; the control session reviews it with Andrea and merges on her yes.
4. `main` is the current, approved state. Each release gets a changelog entry and a git tag.
5. Decisions that repeat are logged in a runbook, only after Andrea says yes to each line.

## How it could map to HubSpot campaigns (proposal: check and adjust with Andrea)

HubSpot itself can't live in git. What git can hold is the record around each change: the plan, the approval, what was done, and the proof it worked.

- **Repo root**: this session's folder, `/Users/afaria/claude-code/lifecycle-ops/Email Campaigns_General Development and Updates` (checked: empty, not a git repo, on Dec 17, 2026). `/Users/afaria/claude-code/lifecycle-ops` itself is not a git repo either (checked).
- **One folder per campaign**, named after its Jira Epic (follow `/Users/afaria/claude-code/lifecycle-ops/session-naming-convention.md`).
- **One change file per HubSpot change**, e.g. `<campaign>/changes/2026-12-17-<short-name>.md`, with:
  - Plan: what will change, where in HubSpot (page name, ID, link), why (Andrea's words), Jira key
  - Before: what HubSpot showed before the change, read through the HubSpot connector
  - Approval: Andrea's yes, quoted, with date
  - Done: what was changed, when, by whom
  - Verified: what HubSpot shows after the change, and how it was checked
- **Flow**: plan on a branch → pull request = review of the plan → merge on Andrea's yes → execute in HubSpot → commit the Done and Verified parts.
- **Campaign `CHANGELOG.md`**: one line per executed change.

## Existing lifecycle-ops rules this must fit (read `/Users/afaria/claude-code/lifecycle-ops/CLAUDE.md`)

- "HubSpot changes: log them for Romil Yadav's daily note": every HubSpot change still goes to `hubspot-changes-romil/pending-changes.md` the same day. The git change file adds to that log; it doesn't replace it.
- "HubSpot findings: log them": findings still go to `hubspot-findings/hubspot-findings-log.md`.
- Andrea, Oct 29, 2026: "I can create drafts without permission. Publishing and executing and changing contacts need a NOTIFICATION, NOT A PERMISSION". The PR approval step must not contradict this. Ask Andrea which changes need a PR and which only need the Romil log.
- The `email-campaign-setup` skill (repo `afaria-web/my-skills`) already creates the Jira Epic, seven Tasks and nested sessions for each campaign, and lifecycle-ops campaign sessions run in `/Users/afaria/claude-code/lifecycle-ops`, not in this folder. Any change to how that skill works goes to the session "Skill: email-campaign-setup", reviewed by "Custom skills: create, review, update". Don't edit the skill from here.

## Decisions to get from Andrea before building anything

1. GitHub repo name, and private or public (creating it is Andrea's call).
2. Scope: new campaigns only, or also move or copy the existing `GEB-...` campaign folders in `/Users/afaria/claude-code/lifecycle-ops`?
3. Which HubSpot changes go through a pull request, and which are only logged (see the Oct 29 rule above).
4. One nested session per campaign, or does each campaign's existing Session 00 (from `email-campaign-setup`) play that role?
5. The runbook file name for this process (her rule: `<process>-runbook.md`).

## What to do now

Read the files named above. Then reply with your proposed setup and the five decisions as questions, and wait for Andrea's go-ahead. Don't create the repo, folders or files until she says yes.

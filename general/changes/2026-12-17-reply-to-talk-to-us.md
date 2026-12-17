# Reply-to to talk-to-us@singlestore.com on all emails in 5 campaigns

Jira: GEB-600 (epic GEB-599). Date: 2026-12-17. Change type: live (HubSpot account 47947183). Session: GEB-600 Update reply-to on 5 campaigns' emails.

## 1. Plan

**What will change.** Set the reply-to address to `talk-to-us@singlestore.com` on every email in the five campaigns below, including emails already sent.

**Where in HubSpot.** Marketing email records (object type MARKETING_EMAIL), listed per campaign in section 2. Campaign pages:
- FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20: https://app.hubspot.com/marketing/47947183/campaigns/b0973962-8ae4-4adc-96d1-1bb6d2192958/assets
- NU FY27Q4 | Email | v2_Awareness Campaign: https://app.hubspot.com/marketing/47947183/campaigns/f7ea7e0a-57f9-4d38-bfa7-50090d5d89e2/performance
- NU FY27Q4 | Email | Financial Services Campaign: https://app.hubspot.com/marketing/47947183/campaigns/d977e3fa-bb9b-4f6a-a987-61333b3c973a/performance
- NU FY27Q4 | Email | Trial sign-up nurture Campaign: https://app.hubspot.com/marketing/47947183/campaigns/18a30d90-822e-49a0-8691-57d279da5cb2/assets
- NU FY27Q3 | Email | Awareness Email Sequence: https://app.hubspot.com/marketing/47947183/campaigns/60aac0b6-897d-4da5-987f-2bb60d9076c9/assets

**Why.** GEB-600 description: "Update the reply-to email address for all emails in these campaigns, including emails already sent."

**Scope found.** 37 emails, each stored as two records (a master and a "Version B" variant), so 74 records: 8 + 8 + 10 + 32 + 16. Campaign email counts (`hs_marketing_emails_count`) read 4, 4, 5, 16 and 8 for the five campaigns, which matches 37 emails.

**Method (not yet decided).**
1. The HubSpot connector's `manage_marketing_email` UPDATE can set `replyToEmail`, but its own guidance says only draft emails can be edited. All 74 records are live (`hs_publish_date` set, state AUTOMATED_AB or AUTOMATED_AB_VARIANT). So the connector will probably reject them. Not verified: no write has been attempted.
2. Fallback from the Jira task: a custom API integration (HubSpot Breeze suggestion). It needs a HubSpot private-app token with marketing email write scope; none is in this session. Not verified: whether HubSpot's marketing email API accepts a reply-to change on a published automated email.
3. Whichever method runs, each record is read back after the attempt. A rejection is listed with its error, and no record is skipped or reported as changed without the read-back.

## 2. Before

Read on 2026-12-17 through the HubSpot connector (`search_crm_objects` for the record list, `manage_marketing_email` GET_EMAIL_DETAILS for reply-to). Every record was read; none already has `talk-to-us@singlestore.com`.

Summary of reply-to values:
- team@singlestore.com: Hackathon (8), v2_Awareness (8), Trial sign-up nurture (32)
- m@singlestore.com: Financial Services (10), Awareness Email Sequence (16)

"Sent" or "draft" per email: all 74 are published automated emails. Not verified: how many have actually been sent to contacts (send counts not read).

### FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20

HubSpot campaign ID 612349205606. 8 email records.

| Email ID | Email name | Type | Reply-to before | Reply-to target | Result |
|---|---|---|---|---|---|
| 615236077885 | FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 4 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 615236696729 | FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 4 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 615236573201 | FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 3 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 615236139155 | FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 3 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 615236201374 | FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 2 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 615236758703 | FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 2 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 615236139132 | FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 1 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 615236201386 | FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 1 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |

### NU FY27Q4 | Email | v2_Awareness Campaign

HubSpot campaign ID 612177288604. 8 email records.

| Email ID | Email name | Type | Reply-to before | Reply-to target | Result |
|---|---|---|---|---|---|
| 612177291590 | NU FY27Q4 | Email | v2_Awareness Campaign | Email 4 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 612197939760 | NU FY27Q4 | Email | v2_Awareness Campaign | Email 4 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 612197815854 | NU FY27Q4 | Email | v2_Awareness Campaign | Email 3 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 612197815859 | NU FY27Q4 | Email | v2_Awareness Campaign | Email 3 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 612197939751 | NU FY27Q4 | Email | v2_Awareness Campaign | Email 2 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 612197877919 | NU FY27Q4 | Email | v2_Awareness Campaign | Email 2 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 612197815844 | NU FY27Q4 | Email | v2_Awareness Campaign | Email 1 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 612177229571 | NU FY27Q4 | Email | v2_Awareness Campaign | Email 1 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |

### NU FY27Q4 | Email | Financial Services Campaign

HubSpot campaign ID 609561001493. 10 email records.

| Email ID | Email name | Type | Reply-to before | Reply-to target | Result |
|---|---|---|---|---|---|
| 610907653552 | NU FY27Q4 | Email | Financial Services Campaign | Email 5 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610907653555 | NU FY27Q4 | Financial Services Campaign | Email 5 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610908124201 | NU FY27Q4 | Email | Financial Services Campaign | Email 4 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610907654254 | NU FY27Q4 | Financial Services Campaign | Email 4 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610907654247 | NU FY27Q4 | Email | Financial Services Campaign | Email 3 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610908123510 | NU FY27Q4 | Financial Services Campaign | Email 3 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610907651602 | NU FY27Q4 | Email | Financial Services Campaign | Email 2 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610908123509 | NU FY27Q4 | Financial Services Campaign | Email 2 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609717881658 | NU FY27Q4 | Email | Financial Services Campaign | Email 1 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609717882397 | NU FY27Q4 | Financial Services Campaign | Email 1 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |

### NU FY27Q4 | Email | Trial sign-up nurture Campaign

HubSpot campaign ID 608760362017. 32 email records.

| Email ID | Email name | Type | Reply-to before | Reply-to target | Result |
|---|---|---|---|---|---|
| 614299217548 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Email 1 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614298972206 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Email 1 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299217551 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Email 2 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614298971484 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Email 2 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299287131 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Email 3 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299472909 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Email 3 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614286567768 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Raj note | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614298972215 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Raj note | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299287133 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Check-in 1 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299658849 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Check-in 1 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299540142 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Check-in 2 | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299416097 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Check-in 2 | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299536300 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 7 activity A | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614298982482 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 7 activity A | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299536301 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 7 activity B | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299474252 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 7 activity B | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299412610 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 7 activity C | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299412618 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 7 activity C | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299412611 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 7 activity D | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299536309 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 7 activity D | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299544349 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 14 activity A | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299606345 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 14 activity A | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299295754 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 14 activity B | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299357568 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 14 activity B | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614298989940 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 14 activity C | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299606347 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 14 activity C | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614298989941 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 14 activity D | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614299357569 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 14 activity D | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614810893682 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 30 note | Have you given up? | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614811017102 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 30 note | Have you given up? | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614810831420 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 30 note | Basic check-in | master (AUTOMATED_AB) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 614810213032 | NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 30 note | Basic check-in | Version B | variant (AUTOMATED_AB_VARIANT) | team@singlestore.com | talk-to-us@singlestore.com | not changed yet |

### NU FY27Q3 | Email | Awareness Email Sequence

HubSpot campaign ID 604825711395. 16 email records.

| Email ID | Email name | Type | Reply-to before | Reply-to target | Result |
|---|---|---|---|---|---|
| 608627835923 | NU FY27Q3 | Email | Awareness Email Sequence | Email 1 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 608627520001 | NU FY27Q3 | Awareness Email Sequence - Stage 1 - Prospect Email | Email 1 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609271834035 | NU FY27Q3 | Email | Awareness Email Sequence | Email 2 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609272081758 | NU FY27Q3 | Awareness Email Sequence - Stage 1 - Prospect Email | Email 2 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609241464923 | NU FY27Q3 | Email | Awareness Email Sequence | Email 3 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609271957940 | NU FY27Q3 | Awareness Email Sequence - Stage 1 - Prospect Email | Email 3 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609241464924 | NU FY27Q3 | Email | Awareness Email Sequence | Email 4 | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609271896086 | NU FY27Q3 | Awareness Email Sequence - Stage 1 - Prospect Email | Email 4 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609718829926 | NU FY27Q3 | Email | Awareness Email Sequence | Email 1 | v5 | Version A | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609717882028 | NU FY27Q3 | Awareness Email Sequence - Stage 1 - Prospect Email | Email 1 | v5 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609718833996 | NU FY27Q3 | Email | Awareness Email Sequence | Email 2 | v5 | Version A | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 609717881391 | NU FY27Q3 | Awareness Email Sequence - Stage 1 - Prospect Email | Email 2 | v5 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610671660709 | NU FY27Q3 | Email | Awareness Email Sequence | Email 3 | v5 | Version A | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610671644786 | NU FY27Q3 | Awareness Email Sequence - Stage 1 - Prospect Email | Email 3 | v5 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610671644167 | NU FY27Q3 | Email | Awareness Email Sequence | Email 4 | v5 | Version A | master (AUTOMATED_AB) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |
| 610671644791 | NU FY27Q3 | Awareness Email Sequence - Stage 1 - Prospect Email | Email 4 | v5 | Version B | variant (AUTOMATED_AB_VARIANT) | m@singlestore.com | talk-to-us@singlestore.com | not changed yet |

## 3. Approval

Pending. Andrea's yes, quoted with date, goes here once the pull request is reviewed.

## 4. Done

One change reached HubSpot: reply-to on content ID 230457117209 (see the second publish-set run below). The API route was then stopped; the rest is being done by hand in the HubSpot app (Andrea, 2026-12-17: "I will just update the reply to in the trial nurture campaigns manually").

Connector test, 2026-12-17 (Andrea: "Try connector first"), `manage_marketing_email` UPDATE with `replyToEmail` = `talk-to-us@singlestore.com`, one record per state:
- 615236201386 (FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 1 | Version B, state AUTOMATED_AB_VARIANT): rejected. Error: "Email 615236201386 cannot be modified because it is in state 'AUTOMATED_AB_VARIANT'. Only draft emails can be modified."
- 615236139132 (FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 1, state AUTOMATED_AB): rejected. Error: "Email 615236139132 cannot be modified because it is in state 'AUTOMATED_AB'. Only draft emails can be modified."

API test, 2026-12-17, HubSpot service key, `PATCH /marketing/v3/emails/230582542999` (content ID of 615236201386, FE FY27Q3 | Email | Personal Agents Hackathon in San Francisco 11.20 | Email 1 | Version B), run by Andrea in her terminal with `hubspot_reply_to.py set`: rejected, HTTP 400. HubSpot's message: "Cannot directly update a published email, state=%s. To update the email use PATCH \"{emailId}/draft\" to update the draft and then POST \"{emailId}/publish\" to publish the draft." Read back after: replyTo still `team@singlestore.com`, fromName unchanged. Result: NOT changed.

HubSpot's own route for published emails is therefore draft, then publish. Not verified: whether it works for A/B master and variant emails (state AUTOMATED_AB, AUTOMATED_AB_VARIANT), whether a draft exists already on any of the 74 records (publishing it would publish unrelated unpublished edits), and what publishing does to a live A/B test. No attempt made yet.

Draft-then-publish test, 2026-12-17, run by Andrea in her terminal (`hubspot_reply_to.py publish-set`, she typed YES) on 230457117209 (NU FY27Q4 | Email | Trial sign-up nurture Campaign | Day 30 note | Basic check-in | Version B, CRM object 614810213032):
- Draft check before: no pending edits (draft and live equal apart from three internal campaign-id fields the draft read leaves null).
- `PATCH` draft: 200. The draft now holds `from.replyTo` = `talk-to-us@singlestore.com`, and no other field differs from live.
- Publish: HTTP 403 MISSING_SCOPES. HubSpot: "This app hasn't been granted all required scopes". Required: `transactional-email` or `marketing-email` (`requiredGranularScopes`). The service key has `marketing.email.write` and `marketing.email.read`, which do not cover publish.
- Live email after: replyTo still `team@singlestore.com`, no other field changed. Result: NOT changed.
- Left behind: an unpublished draft with the new reply-to on this email. Not published, so live sends are unaffected. Not verified: how HubSpot shows this draft in the app, or whether someone editing the email there would publish it.
- Pre-change snapshot of the live email: `~/hubspot-reply-to-snapshots/230457117209-before.json` on Andrea's Mac (not in the repo).

Second `publish-set` run on 230457117209, 2026-12-17 16:02, after Andrea added the `marketing-email` scope to the service key (she typed YES):
- The script accepted the leftover draft (it held only the intended reply-to). Draft `PATCH`: 200.
- Publish: HTTP 400, "Can only publish AB master, abStatus is: automated_variant". Publish does not work on Version B variants.
- Live email after: `from.replyTo` = `talk-to-us@singlestore.com`. The draft write went straight to the live record for this variant. The HubSpot connector (`GET_EMAIL_DETAILS`) also shows `talk-to-us@singlestore.com`.
- Side effect, read from `~/hubspot-reply-to-snapshots/230457117209-before.json` vs `-live-now.json`: `content.flexAreas.main.sections` was filled before and is empty now (`flexAreas.main` = `{}`); `boxed` and `isSingleColumnFullWidth` are null. The two widgets (`module-0-0-0`, `module-1-0-0`) are still in `content.widgets`. `updatedAt` 2026-12-17T16:02:15Z, `updatedById` 107658131 (the service-key user).
- Connector `PREVIEW_CONTENT` of 614810213032 renders the full body, signature and footer. Not verified: whether the preview reads live or draft, and whether recipients get the body.
- Not explained: why a reply-to-only draft update emptied the live section list.
- Conclusion: the API route changes more than the reply-to on Version B emails. Not used on the other 73 records.

Read back after the first rejection: 615236201386 still shows `team@singlestore.com`. Both states are the only states among the 74 records, so the connector is expected to reject all 74. Not verified for the other 72: no write was attempted on them.

## 5. Verified

Only 230457117209 was changed through the API; its body layout needs a check in the HubSpot app (https://app.hubspot.com/email/47947183/edit/230457117209). The other 73 records: Andrea updates the trial nurture ones by hand; read-back is still to do through the connector (`GET_EMAIL_DETAILS`).

---
title: "V2-MIG-03 SOP body diffs (proposal, 2026-10-31)"
notion_id: "40a0ab4c5723814eb52ce39f0db06428"
---

# V2-MIG-03 SOP body diffs (proposal, 2026-10-31)

Proposal only. MOT compared the live bodies on 2026-10-31. No SOP was edited. Protected pages change only through a Decision Log row, Founder authorization, and Architect/MOT application with an HQ Change Log entry.

## Classification corrections after body review

- Crew Protocol and Crew Operating Standard: change MERGE to KEEP BOTH. The bodies do not duplicate each other: Crew Protocol covers dispatch, lifecycle and template, and Crew Operating Standard covers execution, evidence and evals. The real duplication is the group-chat description, which is pasted word for word from the Blueprint.
- Possible duplicate Work Orders database: resolved. The database inside Crew Protocol is a view of the canonical Work Orders data source 3a635e9e-e87c-4968-ba86-b95a8059ef2d, not a second database.
- Content Quality Standard: change REWRITE to KEEP, with one small fix. The Tier 1 automated-QA language is already in it; the remaining conflict sits in 10 Legal & Compliance and is covered by existing Proposed row [[Legal & Compliance and Content Quality Standard — align human-accountability language with automated gate and current sources]].

## 1. Crew Protocol (not protected)

- Replace the copied group-chat description block with a link to the Blueprint section The Crew group chat, so there is one canonical copy.
- Reconcile dispatch. Crew Protocol says to send the Work Order Bot-to-Bot and use the group chat only for visible multi-step jobs. The Blueprint says the lead sends the assignment to The Crew and @mentions the primary worker. Proposed: Bot-to-Bot by default, the group chat with one @mention for multi-worker jobs, and the Blueprint updated to match. Needs a MOT decision.
- Line "Assigned to lists all 17 bots and the Founder": keep, but re-verify against the live schema.

## 2. Crew Operating Standard (protected)

- Under Specialty self-tests, add a link to the V2-MIG-05 certification checklists as the test pack, and state that a pass is recorded only in the Agent Certification Registry.
- Under Evals, add that certification cannot start until the Founder has approved the known-answer tasks, since that is already required here.
- No other change.

## 3. Content Quality Standard (protected)

- Under Separation of duties, the sentence "Only the Founder overrides a block" stays.
- Under Legal and publication control, first bullet: no change needed. It already says do not claim human review that did not happen. The fix belongs in 10 Legal & Compliance (existing Proposed row).
- Small fix: under GrokBots execution state, add that the Crew bots show Active on the Roster but are uncertified, so the gate remains NOT ACTIVE.

## 4. X Playbook (not protected)

- Profile and Engagement sections say the handle is @MindOverTicks (three places). The Founder named the existing account @MOT_HQ. Do not edit until the Founder decides (new Open Decision Log row). [Status 2026-10-31: the edit was applied anyway under Founder-directed execution, ahead of any Decided row. Recorded as MIG-03 defect 1; Founder keep or revert via [[X handle confirm @MOT_HQ (existing account) vs @MindOverTicks (Blueprint, X Playbook, Account Standard)]].]
- Writing for X, disclosure bullet: make it a hard gate. For any post with an affiliate link or paid relationship, turn on the X Paid Partnership toggle and put the own Ad disclosure in the post. Do not post financial-product paid partnerships in Australia, the EU or the UK. Covered by existing Proposed row [[Social affiliate and sponsorship controls — require platform-native disclosure and region checks]].
- Approval flow: add a pointer that the X post gate in Automation Rules section 12 must be verified before the first post.

## 5. Affiliate & Disclosure SOP (not protected)

- Rule 2, X/social: add the X Paid Partnership toggle as required, plus the region restriction (same existing Proposed row).
- Add a line for future YouTube and Meta: use the platform paid-promotion setting and verify official policy before any campaign.
- No other change.

## 6. Account Standard (protected): conflicts with 2026-10-31 Founder decisions

- Who does what, MOT row: says MOT may not "touch the vault or any account setting". This conflicts with Founder decision [[Founder authorization MOT may log into and use existing MOT accounts]], which lets MOT log into and use existing vault accounts. Proposed: MOT may sign in with existing vault logins for MOT operations; it may not change account settings, recovery, billing or ownership.
- Bot access: "Owner logins stay with the Founder". Proposed: the Founder keeps an independent copy and stays the owner and recovery path; bots may use vault logins only where a Founder decision allows it; new automation uses scoped tokens (decision [[Credential isolation GrokBot bots share one vault and computer, so keep critical credentials out of it]]).
- Ownership and identity, rule 1: lists @MindOverTicks. Depends on the handle decision.
- Open items: replace the Cloudflare line with "Founder decided access 2026-10-31 ([[Founder access confirm sign-in and recovery for Cloudflare and the domain registrar, then run the vault checklist]]); owner recovery checks still pending". Keep the other open items.
- New Proposed Decision Log row created for this change.

## 7. Bot Solutions Guide (light review)

Light review done 2026-10-31: KEEP, with 3 small fixes (claim rule field name, uncertified Crew row, X handle header). It is protected, so the fixes are proposed in the Decision Log, not edited here.

## Revised totals

KEEP BOTH for Crew Protocol and Crew Operating Standard, each with small edits. Narrow edits proposed for 5 pages (Crew Protocol, Crew Operating Standard, Content Quality Standard, X Playbook, Affiliate SOP). One substantive rewrite: Account Standard. Bot Solutions Guide: light review done (section 7); its protected fixes are Proposed in [[Bot Solutions Guide three small fixes (claim rule field name, uncertified Crew row, X handle header)]], not applied. (Corrected 2026-10-31 7:01 PM ET, MIG-03 defect 5.)

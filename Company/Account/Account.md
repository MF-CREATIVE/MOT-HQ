---
title: "Account"
notion_id: "4070ab4c572381ff8effcf06f820685f"
---

# Account

`class Account extends Company` — every business account, credential and recovery path. No instance database: the 16 Account Registry was deleted 2026-11-28 (it held no rows). Steps below that write a registry row are void until the Founder sets a replacement. Protected.

Every business account has a documented holder, a Founder who can recover it, least-privilege agent access and a registry row. No agent becomes the sole administrator, recovery path or effective owner of a critical account.

## Attributes: identities

| Use | Identity |
| --- | --- |
| Existing business services (GitHub, Notion, Cloudflare, Netlify, model providers) | [mforsburg621@gmail.com](mailto:mforsburg621@gmail.com). Verify the actual signed-in principal per service; a listed email is not proof |
| Affiliate and partner accounts | [mindoverticks.admin@gmail.com](mailto:mindoverticks.admin@gmail.com) |
| X @MOT_HQ, Buffer | [mindoverticks.admin@gmail.com](mailto:mindoverticks.admin@gmail.com) |
| Public contact | [hello@mindoverticks.com](mailto:hello@mindoverticks.com) |

Public brand is MindOverTicks; the Founder remains real owner and recovery authority. Never invent entity details or use an agent as legal owner. Operating entity: a proposed Virginia LLC, potentially owned by Forsburg Holdings, LLC. Do not represent formation, ownership or tax status as established until records confirm it. Accounts may sit under the Founder personally today; they move to the LLC, they are not recreated.

## Attributes: roles

| Role | May | May not |
| --- | --- | --- |
| Founder | Create accounts and do every sign-up, passkey, recovery and billing step; set MFA, Owner recovery, Owner access last verified, Provisioning checks = Complete; approve spending and any ownership, recovery or administrator change | n/a |
| Operations role (MOT triages, ADMIN-BOT implements approved email/account/affiliate administration) | Keep registry rows current (metadata only); run the monthly access review; remind the Founder 30 days before renewals, trial ends and cancel-by dates; prepare an account plan as a Work Order | Create accounts, enter passwords, accept terms, change recovery or billing, hold payment methods, set Provisioning checks = Complete |
| MOT | Log into and use existing MOT accounts whose credentials the Founder placed in the approved credential vault, for MOT operations only. Route account work; log decisions | New sign-ups, spending, legal, brand, irreversible actions, protected-page changes without separate Founder approval |
| Other agents | Use only credentials the credential vault grants them, scoped to their job | Create accounts, change settings, reveal or relay credentials, grant themselves access |
| Gauge | Weekly report by Work Order: registry rows at Complete whose Last touched by is not Founder; Critical rows with MFA or Owner recovery Unverified; renewals in 30 days; any field that appears to hold a secret (report without reproducing it) | Fix what it finds |

## Invariants

**Ownership.**

1. Business accounts use the identities above. Never the Founder's personal social accounts unless authorized in a Decision Log row.
2. No false identities, invented legal information or misleading ownership declarations.
3. Record the holder in the registry. Where an account must stay with an individual, record why and get Founder approval.
4. Recovery stays with the Founder.
5. A second account only for a legitimate reason: security, platform policy or business separation. Never to evade a suspension, restriction, identity check or enforcement action. No duplicate accounts; change the email on the existing account where supported.
6. Read a platform's terms before automating anything on it. Re-check quarterly.

**Vault.** An approved credential vault is the only agent-accessible home of passwords, API secrets, recovery codes and authentication material. Notion holds the entry's label (Vault entry name) and which agents may read it (Vault access), nothing more. A credential is scoped to its job; prefer scoped tokens to full logins. Passwords for critical accounts (Cloudflare, domain, GitHub, Gmail, X, payments) also live in the Founder's own password manager, never only in an agent runtime. Agents on one runtime account may share a computer, sessions, files and credential vault, so never treat separate agents as a security boundary; use a separate account when a job needs isolation.

Any credential vault must answer these ten checks before holding new production credentials; record answers with the date, and any No goes in the Decision Log: (1) what it stores, (2) encryption in transit and at rest, (3) sign-in and access control, (4) independent Founder admin access, (5) separate permissions per agent, (6) secrets reach an agent without appearing in prompts or logs, (7) access can be revoked, (8) reads and changes are audited, (9) backup, export and outage recovery, (10) scoped API access or machine identities.

**Owner access.** For every account the Founder can do all twelve without any agent, and records the date in Owner access last verified: sign in; open the business email; reset the password; complete MFA; recover if every agent is unavailable; change administrators; revoke agent access; update recovery methods; see billing; export or recover data where allowed; transfer ownership where supported; close the account. Critical accounts keep an independent recovery path with no circular dependency. Passkeys or hardware keys where supported. Never disable a security control to ease automation.

**Passwords.** One unique, high-entropy password per account. MFA wherever available. Backup codes stay offline. Never send credentials by email, DM or chat, or put them in repos, screenshots, logs, reports or Notion; a link that grants access is a credential. Rotate on suspected compromise, access change or service requirement, not routinely. An exposed credential is revoked or rotated at once, investigated, and logged without reproducing it.

**Agent access.** Least privilege; scoped tokens or low-privilege seats where offered. The registry records the real scope and claims no more. An agent never grants itself access or bypasses a restriction. Founder approval is required for: a binding financial agreement; a purchase above an authorized limit; any change of ownership or owner recovery; disabling a security control; administrator access for an outside party; closing a critical account; any payment or transfer.

**Payment.** Business payments run through a business card or controlled virtual card in the LLC's name, separate from personal spending. The registry holds a nickname only, never card numbers, CVVs or bank details. No agent holds a payment method. Subscriptions, trial ends and cancel-by dates go in the registry. Unexpected charges and failed payments go to the Founder. Prepare a simple business bank account application only when the first $200 of revenue is available for payout; that is a preparation trigger, not authority to open one.

## Methods

**connect(service).** A service is Connected only when identity, scopes, health check and owner are verified, the secret is stored outside Notion and GitHub, and revocation is recorded. Production-enabled also needs tests, audit logging, rate limits, spend controls, failure handling and Founder approval. A requested email is not an account; a connected tool is not production authorization.

**create(account).** The operations role prepares the plan as a Work Order and a Planned registry row. The Founder does the rest.

Before: search the registry for the same purpose; confirm fit and read terms; decide holder, email, username, sign-in, recovery and which agents need access; check for a subscription, purchase or contract (approval required).

During: sign up with the business identity; generate the password; turn on MFA and a passkey or key where supported; confirm email and recovery; check recovery and administration work without any agent; give each agent scoped access.

After: update the registry row (Vault entry name is the label only); record incomplete steps in Open issues; set Provisioning checks = Complete only when purpose and holder are recorded, identity is separate from personal accounts, credentials are only in the credential vault, MFA is configured, owner recovery is verified, agent access is recorded, billing and spend authorization are recorded, the row is complete enough to administer, and limits are in Open issues. Never call an account secure before this.

If a service needs an identity document, CAPTCHA, payment authorization or other human step, stop and ask the Founder.

**maintain().** Monthly with the Founder: holder and administrators; unused permissions; credential vault access; MFA and recovery; cost and renewals; unused accounts; tokens and scopes; security alerts; export and restore readiness.

**close(account).** The Founder decides. First check what it owns: domains, content, data, integrations, affiliate relationships, recovery dependencies. Then Status = Retired. Never close or transfer a critical account without the Founder and a continuity check.

**offboard(agent or runtime).** Revoke credential vault and service access; revoke or rotate shared credentials and tokens; review admin roles and recovery; confirm the Founder keeps access; record changes and remaining risk. Before retiring a runtime identity: inventory its memories, credential vault entries, files, agents, workflows and dependencies; classify each as preserve, rewrite, archive, rotate or discard; confirm the replacement passes access and recovery tests; migrate required credential vault items and rotate stale ones; confirm nothing active depends on it; the Founder gives final confirmation. Disable automation and revoke tokens before deletion. Keep a non-secret migration manifest.

**changeAffiliateEmail().** Locate the existing account and preserve history, referral IDs, commissions and payout settings. Change the email where supported; verify the new email and MFA before removing the old. Changing a contact email does not authorize changing payee, tax or banking fields. Keep credentials in the credential vault and IDs in the registry.

**incident().** Triggers: suspected compromise, exposed credential, unauthorized spending, Founder access under threat. (1) Stop unnecessary operations; set the registry row Needs attention and the Work Order Blocked. (2) Tell the Founder. (3) Revoke exposed tokens or sessions; rotate credentials. (4) Restore Founder recovery and admin access. (5) Check connected services, shared credentials or recovery paths, financial exposure. (6) Keep evidence without reproducing any secret. (7) Log it in the Decision Log (Area = Ops) with a timeline. Never hide an incident, silently change ownership or delete records.

## Known issues

- Buffer: signed in as [mindoverticks.admin@gmail.com](mailto:mindoverticks.admin@gmail.com); channel @MOT_HQ connected and not locked (verified).
- [mindoverticks.hq@gmail.com](mailto:mindoverticks.hq@gmail.com) was the earlier company Gmail; current use unverified.
- Founder sign-in and recovery for Cloudflare and the registrar: not recorded. The registrar is not named in HQ.
- The credential vault checklist has not been run against any runtime.
- Registry rows were seeded from HQ text, not live accounts. Every security field is Unverified.
- Amazon Associates: change the existing account's email to the admin address; no duplicate. Store ID and tracking IDs stay.
- Revoke the Notion integration token the deleted dashboard app used, and remove its Netlify site and repo MF-CREATIVE/mot-hq-dashboard (Founder).

## Instances


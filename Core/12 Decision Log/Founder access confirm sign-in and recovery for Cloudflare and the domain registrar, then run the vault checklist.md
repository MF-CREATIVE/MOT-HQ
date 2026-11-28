---
title: "Founder access: confirm sign-in and recovery for Cloudflare and the domain registrar, then run the vault checklist"
type: "12 Decision Log"
Area: "Ops"
Date: "2026-10-31"
Decided by: "Founder"
Last edited: "2026-10-31T18:14"
Rationale: "A decision recorded before the rebuild says the Founder has no Cloudflare access, and the site and domain depend on it. Account Standard lists the twelve owner-access checks and the ten-point vault checklist. Neither has been run. Founder action: sign in, then record the dates in 16 Account Registry and the answers on the Account Standard page."
Proposed by: "Architect"
Status: "Decided"
notion_id: "4070ab4c572381da9e46ea1c00819252"
---

# Founder access: confirm sign-in and recovery for Cloudflare and the domain registrar, then run the vault checklist

## Founder decision 2026-10-31

Decided by Founder (Stephen Forsburg), under the account-use authorization at [[Founder authorization MOT may log into and use existing MOT accounts|Founder authorization: MOT may log into and use existing MOT accounts]].

- MOT may sign in with the existing Cloudflare vault login ([dash.cloudflare.com](http://dash.cloudflare.com), vault item 2332426) and operate the [mindoverticks.com](http://mindoverticks.com) zone within MOT authority. No password is recorded here.
- Verified by MOT on 2026-10-31 through the Cloudflare connector (read-only): account 2e20daef9e755e01542c710478b88f73 ("[Mforsburg621@gmail.com](mailto:Mforsburg621@gmail.com)'s Account"); zone [mindoverticks.com](http://mindoverticks.com), id eadb03aca484b0c8459ae22fd8cddd94, status active, Free plan, nameservers carol and [grant.ns.cloudflare.com](http://grant.ns.cloudflare.com). DNS: apex and www CNAME to [mindoverticks.pages.dev](http://mindoverticks.pages.dev) (proxied); Cloudflare Email Routing MX, SPF and DKIM present.
- Limits: no spending, plan changes, zone deletion, registrar transfer or destructive DNS changes without separate Founder approval.

## Still Founder-only

This decision grants access; it does not complete the owner recovery checks. Stephen must still personally: sign in to Cloudflare and the domain registrar, confirm MFA and recovery email/phone are owner-controlled, identify the registrar and renewal date, and run the Account Standard vault checklist. Then record the dates in 16 Account Registry (Owner access last verified, MFA, Owner recovery, Provisioning checks = Complete is Founder only). Until then those fields stay Unverified.

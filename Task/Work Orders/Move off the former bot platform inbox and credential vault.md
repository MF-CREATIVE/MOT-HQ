---
title: "Move off the former bot platform inbox and credential vault"
type: "Work Orders"
Status: "Queued"
Type: "Data / Notion"
Assigned to: "Founder"
Requested by: "Founder"
Risk tier: "High"
Created: "2026-11-28T13:15"
Cold archive: false
Reopened: false
Audited: false
Evidence level: "V1 unverified"
Notes: "Opened 2026-11-28 with the decision [[Retire the former bot platform; agent guidance is runtime-generic]]. Founder-only steps: they touch credentials and outside accounts."
---

# Move off the former bot platform inbox and credential vault

The retired platform still holds live integrations that outside services depend on. Each needs moving before the platform account closes.

## Acceptance criteria

- [ ] **Credentials:** every login in the platform's vault (Google, Gmail mindoverticks.admin, GitHub, Netlify, Cloudflare, X @MOT_HQ, others) exists in the Founder's own password manager; passwords the platform held are rotated; the platform vault is emptied.
- [ ] **Agent inbox:** mail sent to `mindoverticks@mail.grokbot.com` and `mot.hq@mail.grokbot.com` is no longer needed; a replacement address is chosen (for example hello@mindoverticks.com).
- [ ] **Affiliate contacts:** contact email updated with [[TC2000]], [[Stock Rover]] and [[TraderSync]], which were given the platform inbox; tracker rows updated.
- [ ] **Live site:** the Organization schema email on mindoverticks.com no longer uses the platform inbox (see [[SEO launch About, Editorial Policy and Contact pages (trust signals)]]).
- [ ] **Account:** the platform subscription or account is cancelled once nothing depends on it.

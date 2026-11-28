---
title: "TradingView widgets on the commercial site — confirm licensing before deployment"
type: "12 Decision Log"
Area: "Legal"
Date: "2026-10-30"
Last edited: "2026-10-30T07:36"
Rationale: "The current TradingView Terms of Use §3 restrict platform content/market data to display-only use, prohibit non-display processing, and generally prohibit commercial use of services/APIs absent a separate agreement. §4 permits specified chart snapshots and widgets in publications with visible attribution. The Site Spec contemplates free widgets on a commercial publisher site that may carry affiliate monetization, but the boundary between the general commercial-use restriction and the specific widget/snapshot permission is not resolved by the workspace. The public homepage fetch did not show a verifiable deployed widget, and the actual site build was not inspected. Recommendation: Web Developer inventories whether widgets are deployed and their exact source/configuration; do not add or alter a widget, extract/calculate/cache data, or use TradingView data in statistics until the current widget terms or written permission are confirmed. Preserve organic attribution exactly; never insert a referral link in widget attribution or HTML. Counsel or TradingView written confirmation is needed if the commercial-use scope remains ambiguous."
Proposed by: "MOT"
Status: "Proposed"
notion_id: "4090ab4c572381ab9fb5d07aa9b7ac70"
---

# TradingView widgets on the commercial site — confirm licensing before deployment

This is a proposed control or policy decision from the 30 October 2026 automated compliance scan. No external terms were accepted, no public content was published, and no legal conclusion is made. Review the rationale and evidence before changing protected pages or entering a binding agreement.

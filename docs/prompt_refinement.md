# Prompt refinement: two devil's-advocate passes

## Original request – hidden ambiguities
“Compare the top five public sector banks on NPA recovery management and create a GitHub ZIP with a Business Ranking dashboard.”

### Devil's advocate – Pass 1: scope and measurement
1. **What does top five mean?** Largest by total business, advances, assets, GNPA exposure, or recovery amount? Each produces a different sample and potential bias.
2. **What is recovery?** Cash recovery, upgrades, OTS, SARFAESI, IBC, DRT, written-off account recovery and write-offs are not interchangeable.
3. **What period?** A single year is volatile; a multi-year series is more informative.
4. **What is the benchmark?** Rupee recovery rewards scale; recovery ratios need a clearly defined eligible denominator.
5. **What does “learning” mean?** Descriptive data, operational diagnosis, best practices, risks and implementable recommendations need separate sections.

**Fix applied:** Define the sample by March 2026 GNPA exposure, use FY24–FY26 trends, label reported amounts carefully, distinguish stock from flow, and mark proxy ratios as non-official.

## Devil's advocate – Pass 2: execution and credibility
1. **Data availability mismatch:** Public sources may not publish every bank's cash-only recovery, ageing, channel mix and fresh slippages in one comparable table.
2. **False precision:** A league-table score without consistent definitions can mislead management.
3. **Dashboard-only risk:** Attractive visuals are not useful without data dictionary, source register and reproducible files.
4. **GitHub readiness:** A ZIP needs a clear folder structure, README, data, methodology, citations and local run instructions.
5. **Decision usefulness:** Recommendations must connect to controllable operational levers and measurable KPIs.
6. **Design accessibility:** “Legible fonts” should mean responsive layout, adequate contrast, readable sizes, clear units and no color-only encoding.

**Fix applied:** Add methodology, caveats, source register, CSV, self-contained HTML, recommendations and a prompt specification that prevents unsupported “best bank” claims.

## Final improved prompt

Act as a senior banking credit-risk and NPA recovery analyst, financial researcher, data analyst and UI/UX designer. Prepare a source-backed comparative study of NPA recovery management across five Indian Public Sector Banks.

**Bank selection:** Select the five PSBs with the highest gross NPA outstanding as at 31 March 2026 using an official Government of India/RBI source. State the selection rule and do not describe this as a ranking by overall bank size or recovery efficiency.

**Period:** Analyze FY2023-24, FY2024-25 and FY2025-26, using consistent reporting dates and clearly labeling stock versus flow measures.

**Research requirements:**
- Compare gross NPA balances, net NPA and ratios where available, annual recovery, fresh slippages, write-offs, provision coverage and recoveries from written-off accounts.
- Separate cash recovery, upgrades, OTS, SARFAESI, IBC, DRT and other channels whenever sources allow.
- Calculate only defensible ratios; disclose numerator, denominator, date and formula.
- Do not call a proxy an official recovery rate.
- Explain bank-specific strengths, weaknesses, trends and data limitations.
- Provide management insights and practical recommendations for early warning, account segmentation, legal resolution, collateral management, data analytics, governance and staff incentives.
- Cite every material factual claim and provide source URLs and access/reporting dates.

**Dashboard:** Create a responsive, self-contained HTML dashboard with a “Business Ranking” theme. Use attractive but restrained corporate colors, legible typography, accessible contrast, responsive tables, clear ₹ crore units, comparative charts, filters where useful, and explanatory footnotes. Ranking criteria must be visible and must not conflate exposure size with efficiency.

**Deliverables:** Produce a GitHub-ready ZIP containing README, source register, methodology, research report, CSV data, dashboard, reproducibility instructions and any code required to regenerate outputs. Do not invent unavailable bank data. Clearly label missing information and distinguish facts, calculations, interpretations and recommendations.

**Quality control:** Verify arithmetic, source alignment, date consistency, chart labels, responsive behavior and ZIP structure before delivery. Include a concise executive summary and a section explaining what additional data would be required for a true operational recovery-efficiency ranking.

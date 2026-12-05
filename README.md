# Public Sector Banks – NPA Recovery Management (India)

A GitHub-ready research and dashboard project comparing five Indian public-sector banks using FY2023-24 to FY2025-26 reported gross NPA and recovery data.

## Project objective
Study the NPA recovery position of large PSBs, compare trends, identify management implications, and propose operational improvements.

## Bank selection
The five banks are selected by descending gross NPA balance as at 31 March 2026 from the official bank-wise annexure: State Bank of India, Punjab National Bank, Union Bank of India, Bank of Baroda and Canara Bank. This is a deliberate exposure-based sample, **not** a ranking by total business or recovery efficiency.

## Quick start
1. Clone/download this repository.
2. Open `dashboard.html` in a modern browser. No server, Python package, API key or external JavaScript library is required.
3. Review `docs/research_report.md` for interpretation, caveats and recommendations.
4. Use `data/psb_npa_recovery.csv` for further analysis in Excel, Python, R or Power BI.

## Repository structure
- `dashboard.html` – responsive Business Ranking dashboard
- `data/psb_npa_recovery.csv` – source-aligned bank-year data and calculated indicators
- `docs/research_report.md` – comparative analysis, findings and recommendations
- `docs/methodology.md` – selection rules, definitions, caveats and calculation notes
- `docs/prompt_refinement.md` – two devil's-advocate reviews and improved research prompt
- `src/validate_project.py` – validates the CSV and dashboard package
- `sources.md` – source register

## Key caution
The parliamentary annexure's bank-wise “amount recovered” is reproduced as reported. It should not automatically be treated as a cash-only recovery measure or divided by closing GNPA to claim an official recovery rate. The dashboard's recovery-to-opening-GNPA ratio is explicitly an **indicative intensity proxy**, not an RBI recovery rate. GNPA is a stock; annual recovery is a flow. Write-offs, upgrades, fresh slippages, recoveries from written-off accounts and portfolio growth affect stock movements.

## Suggested extensions
Add bank-wise advances, GNPA ratio, net NPA, provision coverage, fresh slippages, write-offs, recovery-channel mix (SARFAESI/IBC/DRT/OTS), ageing buckets and secured/unsecured split once consistent bank-level disclosures are assembled.

## Disclaimer
Educational/analytical research only. Not investment advice, legal advice or a substitute for audited disclosures and bank-specific internal MIS.

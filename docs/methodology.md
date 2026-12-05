# Methodology and Data Dictionary

## Study design
- Geography: India
- Population: Public Sector Banks
- Sample: SBI, PNB, Union Bank of India, Bank of Baroda, Canara Bank
- Selection: five highest gross NPA balances in the 31 March 2026 bank-wise official annexure.
- Period: FY2023-24 to FY2025-26.
- Currency: ₹ crore.

## Definitions
- `gnpa_mar_2024_cr`, `gnpa_mar_2025_cr`, `gnpa_mar_2026_cr`: gross NPA outstanding at the stated reporting date; stock measures.
- `recovery_fy2023_24_cr`, `recovery_fy2024_25_cr`, `recovery_fy2025_26_cr`: annual amount recovered as reported in the official annexure; flow measures.
- `gnpa_change_2024_26_pct`: (GNPA at Mar-26 / GNPA at Mar-24 - 1) × 100.
- `recovery_change_2024_26_pct`: (FY26 recovery / FY24 recovery - 1) × 100.
- `fy26_recovery_to_mar25_gnpa_pct`: FY26 reported recovery divided by Mar-25 GNPA balance × 100. This is a rough scale proxy only, not an official recovery rate.

## Important caveats
1. Do not compare a stock and a flow as if they were the same type of measure.
2. Do not infer cash-only recovery unless source definitions explicitly confirm it.
3. Gross NPA movement is affected by fresh slippages, recoveries, upgrades, write-offs, sales/transfers and portfolio growth.
4. The recovery-to-opening-GNPA ratio is not adjusted for the actual eligible pool, intra-year additions or other stock movements.
5. For a rigorous bank performance league table, collect bank-wise opening NPA, fresh slippages, cash recoveries, upgrades, write-offs, AUCA recovery, recovery by legal channel, closing NPA and average advances using consistent definitions.

## Reproducibility
The dashboard is static and uses embedded data. `data/psb_npa_recovery.csv` is the canonical dataset. The HTML can be opened locally without external dependencies.

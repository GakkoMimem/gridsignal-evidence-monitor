# Source register — verified public source selection, 27 November 2026

Only short relevant excerpts and factual figures are bundled. Source URLs are exact; rights to full publications are not assumed. Usage is a limited linked factual demonstration, not redistribution of full documents; specific site licenses not verified. The excerpts retain their original language with normalized whitespace. Retrieval date 2026-11-27. Dates in the UI refer to publication/decision/update as specified below, not event discovery date. The sequence is a curated reading order, not an archived point-in-time dataset. `docs/data.js` is the versioned snapshot and semantic mapping; `tools/bundle.py` reproduces the browser version.

| ID | Issuer/title + exact source | Date / locator | Scope and unit | Classification / handling |
|---|---|---|---|---|
| NVE-17 | [Konsesjonssak 7047](https://www.nve.no/konsesjon/konsesjonssaker/konsesjonssak?id=7047&type=V) | Decision 21.04.2017; Søkt produksjon | Skurdalsåa, Meråker; 13.20 GWh annual plan | observed-sector (regulator-published plan, not actual); decimal normalization |
| NVE-25 | [Konsesjonssak 9165](https://www.nve.no/konsesjon/konsesjonssaker/konsesjonssak?id=9165&type=V) | Decision 21.02.2025; paragraph about installed capacity | Same project; original 3 MW, approved amended 5 MW; NO3 stated on page | observed-sector (published plans); two separate versions, original capacity retrospectively stated |
| NTE-26P | [Utbygging av Skurdalsåa](https://nte.no/energi/vannkraft/skurdalsaa) | Site updated 05.02.2026; Om prosjektet and fremdriftsplan | 12.8 GWh additional production, planned commissioning winter 2026/27 | observed-company (reported plan, not realized generation); revised context based on page's plan amendment. The page contains generic completion wording and a future commissioning plan; no confirmed commissioning inferred. |
| NTE-26H | [Solid halvårsresultat for NTE](https://nte.no/blogg/solid-halvarsresultat-for-nte) | Published 25.08.2026, updated 26.08; project paragraph | approx. 13 GWh annual expected, construction reported on track | observed-company (plan, rounded), same issuer as NTE-26P; compatible with nearest-integer rounding, not independent validation |
| NTE-25A | [Års- og bærekraftrapport 2025](https://nte.no/om-nte/arsrapport2025) | Updated 23.04.2026; Året 2025 oppsummert | NTE 2025 production 5,723 GWh | observed-company, reported actual annual volume; thousands separator removed |
| NTE-25E | [NTE Energi](https://nte.no/om-nte/organisasjon-og-eiere/nte-energi) | Updated 01.06.2026; normal-year production description | NTE normal-year approx. 4.8 TWh | observed-company (reported normal-year estimate), converted to 4,800 GWh. Scope is described as NTE production; portfolio mix/ownership changes and exact normal-year method are not disclosed in the short excerpt, so comparison is indicative. |
| NTE-25C | [Alcoa og NTE inngår kraftavtale](https://nte.no/blogg/alcoa-og-nte-inngar-kraftavtale-for-mosjoen) | Published 03.07.2025; contract paragraph | Alcoa Mosjøen annual contractual volume approx. 525 GWh; July 2025–Dec 2028 | observed-company (contract description, not physical delivery). No contract price known. |

## Calculated and hypothetical
- Capacity change: (5−3) MW = 2 MW; relative = 2/3 ≈66.7%. Both inputs NVE-25, planned capacity, not observed generation.
- Production comparison: 5,723 − 4,800 = 923 GWh, approx. 19% higher than rounded normal-year benchmark. Derived from NTE-25A, NTE-25E. Does not establish operational efficiency, same portfolio scope over time, or forecast.
- Scenario: (5−3) MW × user hours × assumed price kr/MWh. Default 4 h and 500 kr/MWh produce 8 MWh and 4,000 kr gross energy value. Hypothetical; no actual dispatch or commercial position. Zero hours and negative prices permitted, with limits 0–24h and ±10,000 kr/MWh solely to keep demo inputs bounded. No water value/costs/constraint model. The observed plan values remain unchanged.
- Model validation examples are constructed from the selected source's exact spans. Bad candidate is intentionally altered, not factual. Free-text scan outputs are unverified and isolated.

## Excluded data
No internal company data or actual NTE trading/asset positions. No current telemetry or live power prices; no need for them to demonstrate document versioning. NVE's underlying 2017 PDF was found but a page screenshot could not be retrieved in the test environment; therefore its table is not used as a source input. The HTML decisions independently expose the used figures. No external-source licence for full-text bulk redistribution was established. NO3 is from the NVE amendment; NO4/Mosjøen is a geographical bidding-zone label, not a claim about the contract's settlement structure. No commercial model efficacy measured.

Snapshot SHA-256: 0c572824e2e03d98e6da8001f8a4ae5c1db88358e4d111b6ea4b31a09a29bd95  docs/data.js

## v3 verification
All seven public HTML pages were reopened on 27 November 2026. The numeric excerpts were confirmed; the NTE Energi normal-year page shows an update date of 1 June 2026, now recorded instead of the prior unknown date. No other source fields or numerical inputs were changed.

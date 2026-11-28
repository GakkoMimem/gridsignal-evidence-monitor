<div align="center">

# GridSignal

**From fragmented market information to traceable evidence.**

An interactive evidence monitor for the Norwegian power market.

*Follow real regulatory decisions, reconcile company disclosures and inspect the evidence behind every number.*

[**Application source**](gridsignal-evidence-monitor/docs/index.html) · [Standalone HTML](gridsignal-evidence-monitor/GridSignal.html) · [Public source register](gridsignal-evidence-monitor/DATA_SOURCES.md)

**3 real business cases · 7 public sources · 21 engine regression tests**

</div>

![GridSignal — interactive evidence workspace](gridsignal-evidence-monitor/assets/preview.png)

## Overview

Power-market information arrives through regulatory decisions, project updates, annual reports and commercial announcements. Extracting numbers is only the beginning: a useful evidence monitor must preserve context, distinguish revised plans from actual outcomes and make each claim traceable.

GridSignal is an independent proof of concept exploring this workflow using public publications from NTE and the Norwegian Water Resources and Energy Directorate (NVE).

## One project. Four documents. A clearer picture.

The main demonstration follows **Skurdalsåa hydropower plant in Meråker**.

| Evidence | Published figure | Interpretation |
| --- | ---: | --- |
| [Original NVE licence](https://www.nve.no/konsesjon/konsesjonssaker/konsesjonssak?id=7047&type=V) | 13.2 GWh | Original annual production estimate |
| [NVE plan amendment](https://www.nve.no/konsesjon/konsesjonssaker/konsesjonssak?id=9165&type=V) | 3 → 5 MW | Approved change in planned installed capacity |
| [NTE project description](https://nte.no/energi/vannkraft/skurdalsaa) | 12.8 GWh | Revised annual production estimate |
| [NTE half-year update](https://nte.no/blogg/solid-halvarsresultat-for-nte) | ≈13 GWh | Compatible rounding of the revised estimate |

GridSignal preserves historical versions, distinguishes capacity from energy and recognizes compatible rounding without treating two publications from the same issuer as independent confirmation. None of these planned figures is presented as measured production.

## Interactive workbench

| Capability | What it demonstrates |
| --- | --- |
| **Evidence journey** | Introduce documents sequentially and watch the analytical conclusion update. |
| **Source inspection** | Trace each quantity to its supporting text and original publication. |
| **Reconciliation engine** | Normalize units, preserve versions, deduplicate documents and flag incompatible values. |
| **Extraction lab** | Extract supported energy and capacity quantities from new, unverified text. |
| **Model-output validation** | Check structured JSON proposals against curated evidence and reject unsupported claims. |
| **Economic sensitivity** | Explore hypothetical gross energy value with reactive duration and price controls. |
| **Analyst review** | Record a reasoned local approval and export the structured register as JSON. |

### Three real-world cases

- **Skurdalsåa:** Regulatory amendments, revised estimates and publication rounding.
- **NTE production:** 5,723 GWh reported for 2025 versus an approximate 4.8 TWh normal-year benchmark, kept as distinct observations.
- **Alcoa Mosjøen:** Approximately 525 GWh annual contractual volume, distinguished from physical delivery and actual revenue.

See the [source register](gridsignal-evidence-monitor/DATA_SOURCES.md) for exact publications, dates, transformations and assumptions.

## Architecture

```mermaid
flowchart LR
    A[Public source excerpts] --> B[Curated field context]
    B --> C[Numeric extraction and normalization]
    C --> D[Version-aware reconciliation]
    D --> E[Evidence register]
    E --> F[Analyst review and JSON export]
```

All core analysis runs locally in JavaScript in the visitor's browser. No backend, login or API key is required.

| Component | Responsibility |
| --- | --- |
| [data.js](gridsignal-evidence-monitor/docs/data.js) | Public-source snapshot and curated semantic fields |
| [engine.js](gridsignal-evidence-monitor/docs/engine.js) | Extraction, normalization, reconciliation and validation |
| [app.js](gridsignal-evidence-monitor/docs/app.js) | Interactive workflow, inspection, review and export |
| [index.html](gridsignal-evidence-monitor/docs/index.html) / [style.css](gridsignal-evidence-monitor/docs/style.css) | Responsive Norwegian-language interface |
| [tests](gridsignal-evidence-monitor/tests) | Engine regression tests and browser checks |
| [tools](gridsignal-evidence-monitor/tools) | Standalone HTML bundling |

## Run locally

Download the [standalone HTML](gridsignal-evidence-monitor/GridSignal.html) and open it in a browser, or clone the repository:

```bash
git clone https://github.com/GakkoMimem/gridsignal-evidence-monitor.git
cd gridsignal-evidence-monitor/gridsignal-evidence-monitor
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000/.

## Verification

```bash
node --test tests/engine.test.cjs
python3 tools/bundle.py
```

The release documentation records 21 passing engine regression tests and browser workflow checks at six viewport sizes. Tests cover unit conversion, source spans, version separation, duplicate handling, incompatible values, scenario calculations and model-output validation.

To reproduce browser checks, install Python Playwright and Chromium and run `python3 tests/browser.py` (set `CHROMIUM` if needed).

## Scope and limitations

GridSignal is a dated public-source prototype, not a live market feed or operational decision system. Event membership and semantic field mappings are curated; numerical extraction and reconciliation are deterministic. It does not crawl websites, automatically classify arbitrary events or execute a live language model. Economic scenarios are hypothetical and do not estimate actual revenue or profitability. Review state is session-local.

GridSignal is independent and is not affiliated with or endorsed by NTE or NVE.

---

<div align="center">

**Traceable evidence. Explicit assumptions. Reproducible analysis.**

</div>

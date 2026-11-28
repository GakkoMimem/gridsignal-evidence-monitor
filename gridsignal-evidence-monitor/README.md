# GridSignal — Evidence Monitor

An independent proof of concept for traceable intelligence in the Norwegian power market. GridSignal demonstrates how public reports and regulatory decisions can be reconciled into a structured evidence register. It is not affiliated with or endorsed by NTE.

![GridSignal interface](assets/preview.png)

## Explore

- **Skurdalsåa:** follow the approved capacity amendment, revised production estimate and subsequent rounded publication.
- **NTE production:** distinguish reported annual production from a normal-year estimate.
- **Alcoa Mosjøen:** distinguish contracted energy volume from physical delivery.
- Inspect supporting text and original source links, test numeric extraction and model proposals, and approve and export a reviewed register as JSON.

## Run locally

Open `GridSignal.html` in a browser, or run:

```sh
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000/. No API keys, backend, dependencies or login are required to use the app. All analysis runs in the browser; inputs and review state are session-local.

## Implementation

- `docs/data.js` — seven short public-source excerpts, provenance and curated semantic mapping.
- `docs/engine.js` — numeric extraction, unit normalization, evidence offsets, version-aware reconciliation, deduplication, validation and scenario calculations.
- `docs/app.js` — interactive workflow, source inspection, review and JSON export.
- `docs/style.css` and `docs/index.html` — responsive interface.
- `DATA_SOURCES.md` — source register, scope, transformations and assumptions.

## Tests

```sh
node --test tests/engine.test.cjs
python3 tools/bundle.py
```

The 21 engine regression tests passed on 28 November 2026. The browser workflow was previously exercised at six viewport sizes using the bundled application. To reproduce browser checks, install Python Playwright and Chromium, then run `python3 tests/browser.py` (set `CHROMIUM` to your browser executable if required).

## Deployment

GitHub Pages: deploy from branch `main`, folder `/docs`. No build step is required. Public hosting must be verified after activation.

## Scope and limitations

The application uses curated case membership and semantic fields plus a deterministic numeric engine. It does not automatically crawl websites, identify arbitrary events, run a live language model or access internal systems. Model proposals are validated against curated evidence. Pasted text remains separate from the verified register. Economic scenarios are hypothetical, not actual revenue or operating recommendations. The data is a dated snapshot, not a live market feed. Source excerpts are short and linked; consult the original publications. No rights to redistribute full external publications are asserted.

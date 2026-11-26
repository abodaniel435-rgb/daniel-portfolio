# Trinity Lightings — TechPanta-informed fullstack rebuild

## What was done
- Redesigned with the shared token/component system derived from the TechPanta audit
  (`../shared/tokens.css`, `../shared/base.css`). No original colour values were preserved verbatim;
  each site now uses semantic colour, type, spacing and motion tokens.
- Converted the static/browser-only experience into a real fullstack site: semantic HTML ->
  JSON API (`/api/records`) -> SQLite (`data/records.db`). Records persist across restarts.
- Kept the project's own purpose and copy from `projects.json`; nothing was invented about features
  that were not already claimed by the source portfolio.
- CurrenSee is included again at the user's request; no project is excluded.
- The original static tool is preserved unchanged under `original/` and linked from the header, so no existing functionality was lost.


## Design rules applied
P1 hierarchy before spectacle · P2 tokens first · P3 UI + mono data faces · P4 colour by task
density · P5 spacing rhythm · P6 state-named motion · P7 progressive enhancement · P9 visible
reversibility · P10 structural accessibility · P11 localisation in the interface.

## Run
Standalone: `python app.py` then open <http://127.0.0.1:8800/>.
All sites at once: `python ../portal.py` then open <http://127.0.0.1:8900/>.

## Source
Upstream project source: https://github.com/abodaniel435-rgb/daniel-portfolio/tree/main/sites/trinity-lightings
Evidence: `../../design_intelligence/11_techpanta_patterns.md`

# Daniel portfolio ? TechPanta-informed fullstack rebuild

This workspace rebuilds **27 of the 28 projects** on
<https://abodaniel435-rgb.github.io/daniel-portfolio/>. **CurrenSee was excluded**, as requested.

The original cloned repository is untouched in `upstream/` for comparison and as a source of truth.

## What changed

1. **Design, not decoration.** Every rebuilt front door uses the shared token system in
   `shared/tokens.css` and `shared/base.css`, derived from `design_intelligence/11_techpanta_patterns.md`:
   semantic colour/type/space/motion tokens, a variable UI face plus a monospaced data face,
   hierarchy before effects, state-named motion, reduced-motion support, progressive enhancement,
   visible focus, skip links, landmarks and native form controls.
2. **Real fullstack behaviour.** Each site now has a FastAPI JSON API and a SQLite database
   (`sites/<slug>/data/records.db`). Records are created, listed and deleted through the UI;
   nothing is faked or kept only in browser storage.
3. **No functionality lost.** Where an original browser tool existed, it is copied unchanged to
   `sites/<slug>/original/` and linked as **Classic tool** in the header. The rebuilt page is the
   new front door, not a replacement that deletes the old tool.
4. **Honest localisation and safety.** Amounts are shown in naira, timestamps in ISO form, and the
   exact record is identified before deletion. The API validates all input.

## Site inventory (27 sites)

| Slug | Site | Theme | Original tool preserved |
|---|---|---|---|
| `city-of-gold-estates` | City of Gold Estates | light | no |
| `rentjury` | RentJury | dark | yes |
| `abosodion-farm` | ABOSODION Farm | light | yes |
| `farmcoop` | FarmCoop | light | no |
| `thatguys-fitness` | ThatGuys Fitness | light | yes |
| `moonlight-events` | Moonlight Events | light | yes |
| `trinity-lightings` | Trinity Lightings | light | yes |
| `skycast` | SkyCast | dark | yes |
| `hotel-miramar` | Hotel Miramar SG | light | no |
| `campus-coin` | Campus Coin | dark | no |
| `meditrack` | MediTrack | dark | no |
| `ajocircle` | AjoCircle | dark | no |
| `routepilot` | RoutePilot | dark | no |
| `nairadesk` | NairaDesk | dark | no |
| `pricedesk` | PriceDesk | dark | no |
| `forgestack` | ForgeStack | dark | no |
| `kite-courier` | Kite Courier | light | no |
| `payrite` | PayRite | dark | yes |
| `suncost` | SunCost | dark | yes |
| `sealcheck` | SealCheck | dark | yes |
| `fuelmeter` | FuelMeter | dark | yes |
| `marketrate` | MarketRate | light | yes |
| `feesplan` | FeesPlan | dark | yes |
| `landedcost` | LandedCost | light | yes |
| `cropkeep` | CropKeep | dark | yes |
| `riderpool` | RiderPool | light | yes |
| `recircle` | ReCircle | light | yes |

## Run it

```powershell
cd "C:\Users\HI\Documents\Default Project"
python portfolio_rebuild/portal.py
```

Open <http://127.0.0.1:8900/> to see the index of all rebuilds. Each site is also standalone:

```powershell
cd portfolio_rebuild/sites/rentjury
python app.py
```

Then open <http://127.0.0.1:8800/>.

## Verification performed

- `python portfolio_rebuild/verify.py` ? 27/27 pages and APIs returned healthy responses;
  create ? read ? delete persistence passed for every site; 4 representative sites passed
  browser-level create/delete at desktop and mobile widths with zero JavaScript errors.
- All 16 preserved original tools returned HTTP 200 under `/<slug>/original/`.
- Screenshots written to `data/screenshots/rebuilds/`.

## Limits

- These are **local rebuilds**. I did not push to your GitHub repository or cloud hosts, so live
  URLs still serve the original versions until you deploy these files.
- The new backend is a shared, domain-neutral record desk. It proves each site is genuinely
  fullstack; it is **not** a rewrite of each original calculator's business logic. The original
  tool remains available under `/original/`.
- External hosted apps (Hotel Miramar, Campus Coin) and the paid City of Gold site were not
  modified on their live hosts. Their rebuilt front doors here are local only.
- CurrenSee was not read, copied or rebuilt.

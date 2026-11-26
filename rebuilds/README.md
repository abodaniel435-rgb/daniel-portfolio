# Daniel portfolio ? TechPanta-informed fullstack rebuild

This workspace rebuilds **all 28 projects** on
<https://abodaniel435-rgb.github.io/daniel-portfolio/>. CurrenSee was restored at your request.

The original cloned repository is untouched in `upstream/` for comparison and as a source of truth.

## What changed

1. **TechPanta grammar, not a generic theme.** Every front door uses the shared token system in
   `shared/tokens.css` and `shared/base.css`, derived from `design_intelligence/research/techpanta_synthesis.md`:
   a three-step dark canvas (`#021224 / #031e36 / #0a1f45`) or light commerce canvas, a cyan signal
   colour, rim borders, clipped HUD corners, an angular display face, a monospace data face, a
   scroll-linked progress rail, state-named motion and a pre-paint `data-fxq` capability gate.
2. **Real fullstack behaviour.** Each site has a FastAPI JSON API and SQLite database
   (`sites/<slug>/data/records.db`). Records are created, listed and deleted through the UI.
3. **No functionality lost.** Where an original browser tool existed, it is copied unchanged to
   `sites/<slug>/original/` and linked as **Classic tool** in the header.
4. **Honest localisation and safety.** Amounts are shown in naira, timestamps in ISO form, and the
   exact record is identified before deletion.

## Site inventory (28 sites)

| Slug | Site | Theme | Original tool preserved |
|---|---|---|---|
| `city-of-gold-estates` | City of Gold Estates | light | no |
| `rentjury` | RentJury | dark | yes |
| `currensee` | CurrenSee | dark | no |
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

Open <http://127.0.0.1:8900/>. Each site is also standalone with `python app.py`.

## Verification

- `python portfolio_rebuild/verify.py` ? 28/28 pages and APIs healthy; create ? read ? delete
  persistence passed for every site; browser-level create/delete passed with zero JS errors.
- All preserved original tools returned HTTP 200.
- `python -m pytest -q` ? 17 passed.

## Limits

- The JSON/SQLite desk needs Python hosting; GitHub Pages serves only the redesigned static front doors.
- The new backend is a shared, domain-neutral record desk, not a rewrite of each original calculator.
- CurrenSee is included; external hosted apps were not modified on their live hosts.

# Center for Family Culture — Skopje

Planning workspace for a family cultural center in a 900 m² villa in Zdanec (Karpoš), Skopje:
a premium family café, concept shop, playrooms, art studio, planetarium and garden, run as a
self-funding business plus a grant-funded non-profit (the Center for Family Culture).

Personal project. Self-contained, not connected to any other repository.

## Deliverables
- `family-center-business-plan.html` — the full plan + design lookbook (open in a browser, or serve locally).
- `Center-for-Family-Culture-Plan.pdf` — print/share version of the expanded plan.
- `funding-opportunities.xlsx` — 54 verified local + international funding opportunities (filter Priority = A).
- `skopje-family-center-model.xlsx` — interactive financial model (launch budget, 6-month cashflow, capital stack).

## Build scripts
- `build_plan_v2.py`  — builds the expanded HTML plan from the renders in `renders/`.
- `build_lookbook.py` — earlier business plan + annotated listing-photo lookbook.
- `build_model.py` / `verify_model.py` — financial model spreadsheet + an independent recompute check.
- `build_tracker.py` — the funding-opportunities spreadsheet.
- `render_check.py`  — renders PDF pages to PNG for visual QA.

## Assets
- `renders/`  — 9 photoreal concept renders of the transformed house.
- `listing/`  — the original reklama5 listing photos of the real villa.

## Rebuild
```
python build_plan_v2.py
```
Serve locally:
```
python -m http.server 8799 --directory .
# then open http://localhost:8799/family-center-business-plan.html
```
Regenerate the PDF (headless Edge or Chrome):
```
msedge --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=Center-for-Family-Culture-Plan.pdf file:///C:/Users/User/family-center/family-center-business-plan.html
```

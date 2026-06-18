# Independent recompute of the model logic to confirm the workbook's outputs.
fit, cafe_eq, inv, permits, cont = 10000, 8000, 2000, 3000, 0.10
rent, util, cost_per_head = 2900, 1000, 500
ticket, groups, days = 10, 35, 26
ev_n, ev_p, shop, members, fee = 8, 150, 1500, 60, 15
cafe_cogs, shop_cogs, ev_cogs = 0.32, 0.55, 0.25
bridge, found_n, found_p, coinv, grants, loan, buffer = 20000, 75, 300, 0, 0, 0, 3000

ramp = [0.30, 0.45, 0.60, 0.75, 0.90, 1.00]
staff = [4, 4, 5, 5, 6, 6]

setup_sub = fit + cafe_eq + inv + permits
setup_total = setup_sub * (1 + cont)

cum = 0
trough = 0
be = None
print(f"{'Mo':>3}{'Rev':>9}{'COGS':>8}{'Gross':>8}{'Fixed':>8}{'Net':>8}{'Cum':>9}")
for i in range(6):
    cafe = ramp[i]*ticket*groups*days
    ev = ramp[i]*ev_n*ev_p
    sh = ramp[i]*shop
    mem = ramp[i]*members*fee
    rev = cafe+ev+sh+mem
    cogs = cafe*cafe_cogs + sh*shop_cogs + ev*ev_cogs
    gross = rev-cogs
    fixed = rent + staff[i]*cost_per_head + util
    net = gross-fixed
    cum += net
    trough = min(trough, cum)
    if be is None and net >= 0:
        be = i+1
    print(f"{i+1:>3}{rev:>9.0f}{cogs:>8.0f}{gross:>8.0f}{fixed:>8.0f}{net:>8.0f}{cum:>9.0f}")

runway = max(0, -trough)
mature_net = gross-fixed
sources = bridge + found_n*found_p + coinv + grants + loan
need = setup_total + runway + buffer
gap = sources - need

print(f"\nSetup total:        {setup_total:>9.0f}")
print(f"Break-even month:   Month {be}")
print(f"Mature monthly net: {mature_net:>9.0f}")
print(f"Operating trough:   {trough:>9.0f}  -> runway needed {runway:.0f}")
print(f"TOTAL NEED:         {need:>9.0f}")
print(f"TOTAL SOURCES:      {sources:>9.0f}  (incl. memberships {found_n*found_p})")
print(f"SURPLUS/(GAP):      {gap:>9.0f}")
print(f"\nWith bridge ONLY (no memberships): sources {bridge}, gap {bridge-need:.0f}")

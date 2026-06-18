from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.workbook.properties import CalcProperties

EUR = '€#,##0;(€#,##0);"-"'
PCT = '0%'
NAVY = '1F4E79'
LIGHT = 'DDEBF7'
YELLOW = 'FFFF00'
BLUE = '0000FF'
GREEN = '008000'
BLACK = '000000'

wb = Workbook()
try:
    wb.calculation = CalcProperties(fullCalcOnLoad=True)
except Exception:
    pass

thin = Side(style='thin', color='BFBFBF')
border = Border(bottom=thin)

def style(ws, addr, value=None, *, bold=False, color=BLACK, size=10, fill=None,
          fmt=None, align=None, italic=False, wrap=False):
    c = ws[addr]
    if value is not None:
        c.value = value
    c.font = Font(name='Arial', bold=bold, italic=italic, color=color, size=size)
    if fill:
        c.fill = PatternFill('solid', start_color=fill)
    if fmt:
        c.number_format = fmt
    if align or wrap:
        c.alignment = Alignment(horizontal=align or 'general', wrap_text=wrap, vertical='center')
    return c

def section(ws, addr, text, span):
    style(ws, addr, text, bold=True, color='FFFFFF', size=10, fill=NAVY)
    col = addr[0]
    row = int(addr[1:])
    from openpyxl.utils import get_column_letter, column_index_from_string
    start = column_index_from_string(col)
    for i in range(span):
        cell = ws.cell(row=row, column=start + i)
        cell.fill = PatternFill('solid', start_color=NAVY)
        cell.font = Font(name='Arial', bold=True, color='FFFFFF', size=10)

def title(ws, text, sub=None, span=8):
    style(ws, 'A1', text, bold=True, size=15, color=NAVY)
    if sub:
        style(ws, 'A2', sub, italic=True, size=9, color='595959')

# ------------------------------------------------------------------ ASSUMPTIONS
a = wb.active
a.title = 'Assumptions'
title(a, 'Skopje Family Center  —  Assumptions',
      'Blue = change freely.  Yellow = check this number.  Monthly ramps (revenue %, staff count) live on the 6-Month Cashflow tab.')

def arow(r, label, val, fmt=EUR, note=None, yellow=False):
    style(a, f'A{r}', label, size=10)
    cell = style(a, f'B{r}', val, color=BLUE, fmt=fmt, align='right',
                 fill=YELLOW if yellow else None, bold=yellow)
    if note:
        style(a, f'C{r}', note, italic=True, size=9, color='7F7F7F', wrap=True)
    return cell

section(a, 'A4', 'ONE-TIME SETUP COSTS', 3)
arow(5, 'Fit-out & furniture', 10000)
arow(6, 'Café / kitchen equipment', 8000)
arow(7, 'Opening inventory', 2000)
arow(8, 'Permits, registration & legal', 3000)
arow(9, 'Setup contingency %', 0.10, fmt=PCT, note='Buffer on the build. Things always cost a bit more.')

section(a, 'A11', 'MONTHLY OPERATING COSTS', 3)
arow(12, 'Rent', 2900)
arow(13, 'Utilities (heat / power / water / net)', 1000, yellow=True,
     note='Estimate only. 900 m2 property + Skopje winter heating can run higher. Confirm with the landlord.')

section(a, 'A15', 'STAFFING', 3)
arow(16, 'Fully-loaded cost per employee / month', 500, yellow=True,
     note='If €500 is NET take-home, the real employer cost is ~€690 (NM social contributions ~28% + 10% income tax). Put the true cost-to-you here.')

section(a, 'A18', 'REVENUE DRIVERS (mature run-rate)', 3)
arow(19, 'Avg spend per visiting group', 10)
arow(20, 'Paying groups per day', 35, fmt='#,##0')
arow(21, 'Open days per month', 26, fmt='#,##0')
arow(22, 'Event bookings per month', 8, fmt='#,##0')
arow(23, 'Avg event booking price', 150)
arow(24, 'Shop sales per month', 1500)
arow(25, 'Recurring paying members', 60, fmt='#,##0',
     note='Monthly members. Different from the one-time founding pre-sale below.')
arow(26, 'Monthly membership fee', 15)

section(a, 'A28', 'COST OF GOODS SOLD (% of that revenue)', 3)
arow(29, 'Café / food & drink COGS %', 0.32, fmt=PCT)
arow(30, 'Shop / retail COGS %', 0.55, fmt=PCT)
arow(31, 'Events COGS %', 0.25, fmt=PCT)

section(a, 'A33', 'CAPITAL SOURCES', 3)
arow(34, 'Your bridge capital', 20000)
arow(35, 'Founding memberships — number pre-sold', 75, fmt='#,##0',
     note='One-time founder buy-in sold BEFORE opening. Your fastest non-dilutive capital.')
arow(36, 'Founding membership price', 300)
arow(37, 'Co-investors / partners', 0, yellow=True,
     note='Key lever. 0 here means you carry the whole thing alone.')
arow(38, 'Grants within 6 months', 0, yellow=True,
     note='Slow (3–9 months) and uncertain. Do NOT count on this for opening-day cash.')
arow(39, 'Loan / supplier credit', 0)
arow(40, 'Safety buffer required', 3000)

a.column_dimensions['A'].width = 38
a.column_dimensions['B'].width = 13
a.column_dimensions['C'].width = 52
a.freeze_panes = 'A3'

# ------------------------------------------------------------------ LAUNCH BUDGET
lb = wb.create_sheet('Launch Budget')
title(lb, 'One-Time Setup Budget')
style(lb, 'A3', 'Item', bold=True, fill=LIGHT)
style(lb, 'B3', 'Cost (€)', bold=True, fill=LIGHT, align='right')
rows = [
    ('Fit-out & furniture', "='Assumptions'!B5"),
    ('Café / kitchen equipment', "='Assumptions'!B6"),
    ('Opening inventory', "='Assumptions'!B7"),
    ('Permits, registration & legal', "='Assumptions'!B8"),
]
r = 4
for label, f in rows:
    style(lb, f'A{r}', label)
    style(lb, f'B{r}', f, color=GREEN, fmt=EUR, align='right')
    r += 1
style(lb, f'A{r}', 'Subtotal', bold=True)
style(lb, f'B{r}', f'=SUM(B4:B{r-1})', bold=True, fmt=EUR, align='right')
sub = r
r += 1
style(lb, f'A{r}', 'Contingency')
style(lb, f'B{r}', f"=B{sub}*'Assumptions'!B9", fmt=EUR, align='right')
cont = r
r += 1
style(lb, f'A{r}', 'TOTAL ONE-TIME SETUP', bold=True, color='FFFFFF', fill=NAVY)
style(lb, f'B{r}', f'=B{sub}+B{cont}', bold=True, color='FFFFFF', fill=NAVY, fmt=EUR, align='right')
LB_TOTAL = r
lb.column_dimensions['A'].width = 34
lb.column_dimensions['B'].width = 15

# ------------------------------------------------------------------ CASHFLOW
cf = wb.create_sheet('6-Month Cashflow')
title(cf, '6-Month Cashflow  —  Launch to Break-even',
      'Revenue ramps from launch toward the mature run-rate set on the Assumptions tab. Blue cells are inputs.')
months = ['Month 1', 'Month 2', 'Month 3', 'Month 4', 'Month 5', 'Month 6']
cols = ['B', 'C', 'D', 'E', 'F', 'G']
style(cf, 'A4', '', bold=True)
for col, m in zip(cols, months):
    style(cf, f'{col}4', m, bold=True, fill=LIGHT, align='right')
style(cf, 'H4', '6-mo total', bold=True, fill=LIGHT, align='right')

# input rows
style(cf, 'A5', 'Revenue ramp (% of mature)')
for col, v in zip(cols, [0.30, 0.45, 0.60, 0.75, 0.90, 1.00]):
    style(cf, f'{col}5', v, color=BLUE, fmt=PCT, align='right')
style(cf, 'A6', 'Staff headcount')
for col, v in zip(cols, [4, 4, 5, 5, 6, 6]):
    style(cf, f'{col}6', v, color=BLUE, fmt='#,##0', align='right')

def crow(r, label, builder, *, bold=False, fill=None, total=True, color=BLACK, fmt=EUR):
    style(cf, f'A{r}', label, bold=bold, color='FFFFFF' if fill == NAVY else color, fill=fill)
    for col in cols:
        style(cf, f'{col}{r}', builder(col), bold=bold, fmt=fmt, align='right',
              color='FFFFFF' if fill == NAVY else BLACK, fill=fill)
    if total:
        style(cf, f'H{r}', f'=SUM(B{r}:G{r})', bold=bold, fmt=fmt, align='right',
              color='FFFFFF' if fill == NAVY else BLACK, fill=fill)

section(cf, 'A8', 'REVENUE', 8)
crow(9, 'Café / food & drink', lambda c: f"={c}5*'Assumptions'!$B$19*'Assumptions'!$B$20*'Assumptions'!$B$21")
crow(10, 'Events / private rentals', lambda c: f"={c}5*'Assumptions'!$B$22*'Assumptions'!$B$23")
crow(11, 'Concept shop', lambda c: f"={c}5*'Assumptions'!$B$24")
crow(12, 'Memberships (recurring)', lambda c: f"={c}5*'Assumptions'!$B$25*'Assumptions'!$B$26")
crow(13, 'Total revenue', lambda c: f'=SUM({c}9:{c}12)', bold=True, fill=LIGHT)

section(cf, 'A15', 'COST OF GOODS SOLD', 8)
crow(16, 'Café COGS', lambda c: f"={c}9*'Assumptions'!$B$29")
crow(17, 'Shop COGS', lambda c: f"={c}11*'Assumptions'!$B$30")
crow(18, 'Events COGS', lambda c: f"={c}10*'Assumptions'!$B$31")
crow(19, 'Total COGS', lambda c: f'=SUM({c}16:{c}18)', bold=True)
crow(20, 'Gross profit', lambda c: f'={c}13-{c}19', bold=True, fill=LIGHT)

section(cf, 'A22', 'FIXED COSTS', 8)
crow(23, 'Rent', lambda c: "='Assumptions'!$B$12")
crow(24, 'Staff', lambda c: f"={c}6*'Assumptions'!$B$16")
crow(25, 'Utilities', lambda c: "='Assumptions'!$B$13")
crow(26, 'Total fixed costs', lambda c: f'=SUM({c}23:{c}25)', bold=True)

crow(28, 'MONTHLY NET', lambda c: f'={c}20-{c}26', bold=True, fill=NAVY)
# cumulative
style(cf, 'A29', 'Cumulative net (operating)', bold=True)
style(cf, 'B29', '=B28', bold=True, fmt=EUR, align='right')
for i in range(1, 6):
    style(cf, f'{cols[i]}29', f'={cols[i-1]}29+{cols[i]}28', bold=True, fmt=EUR, align='right')
# helper 1/0
style(cf, 'A30', 'Net positive? (helper)', italic=True, color='BFBFBF', size=8)
for col in cols:
    style(cf, f'{col}30', f'=IF({col}28>=0,1,0)', color='BFBFBF', size=8, align='right')

# KPIs
style(cf, 'A32', 'Break-even month', bold=True)
style(cf, 'B32', '=IFERROR("Month "&MATCH(1,B30:G30,0),"after month 6")', bold=True, color=NAVY, align='left')
style(cf, 'A33', 'Mature monthly net (Month 6)', bold=True)
style(cf, 'B33', '=G28', bold=True, fmt=EUR, align='right')
style(cf, 'A34', 'Worst cumulative cash (the trough)', bold=True)
style(cf, 'B34', '=MIN(B29:G29)', bold=True, fmt=EUR, align='right')
style(cf, 'A35', 'Operating runway needed to break-even', bold=True, fill=YELLOW)
style(cf, 'B35', '=MAX(0,-MIN(B29:G29))', bold=True, fmt=EUR, align='right', fill=YELLOW)

cf.column_dimensions['A'].width = 34
for col in cols + ['H']:
    cf.column_dimensions[col].width = 12
cf.freeze_panes = 'B5'

# ------------------------------------------------------------------ CAPITAL STACK
cs = wb.create_sheet('Capital Stack')
title(cs, 'Capital Stack  —  Can You Fund It?')
section(cs, 'A3', 'SOURCES OF CAPITAL', 2)
src = [
    ('Your bridge capital', "='Assumptions'!B34"),
    ('Founding memberships (pre-sold)', "='Assumptions'!B35*'Assumptions'!B36"),
    ('Co-investors / partners', "='Assumptions'!B37"),
    ('Grants within 6 months', "='Assumptions'!B38"),
    ('Loan / supplier credit', "='Assumptions'!B39"),
]
r = 4
for label, f in src:
    style(cs, f'A{r}', label)
    style(cs, f'B{r}', f, color=GREEN, fmt=EUR, align='right')
    r += 1
style(cs, f'A{r}', 'TOTAL SOURCES', bold=True, fill=LIGHT)
style(cs, f'B{r}', f'=SUM(B4:B{r-1})', bold=True, fmt=EUR, align='right', fill=LIGHT)
SRC_TOTAL = r

r += 2
section(cs, f'A{r}', 'WHAT YOU NEED TO FUND', 2)
need_start = r + 1
needs = [
    ('One-time setup', "='Launch Budget'!B" + str(LB_TOTAL)),
    ('Operating runway to break-even', "='6-Month Cashflow'!B35"),
    ('Safety buffer', "='Assumptions'!B40"),
]
r = need_start
for label, f in needs:
    style(cs, f'A{r}', label)
    style(cs, f'B{r}', f, color=GREEN, fmt=EUR, align='right')
    r += 1
style(cs, f'A{r}', 'TOTAL NEED', bold=True, fill=LIGHT)
style(cs, f'B{r}', f'=SUM(B{need_start}:B{r-1})', bold=True, fmt=EUR, align='right', fill=LIGHT)
NEED_TOTAL = r

r += 2
style(cs, f'A{r}', 'SURPLUS / (GAP)', bold=True, size=11)
style(cs, f'B{r}', f'=B{SRC_TOTAL}-B{NEED_TOTAL}', bold=True, size=11, fmt=EUR, align='right')
GAP = r
r += 1
style(cs, f'A{r}', 'Verdict', bold=True)
style(cs, f'B{r}',
      f'=IF(B{GAP}>=0,"FUNDED — surplus of "&TEXT(B{GAP},"€#,##0"),"GAP to close: "&TEXT(-B{GAP},"€#,##0"))',
      bold=True, color=NAVY, align='left')
cs.merge_cells(f'B{r}:E{r}')

cs.column_dimensions['A'].width = 36
cs.column_dimensions['B'].width = 16

wb.save(r'C:\Users\User\family-center\skopje-family-center-model.xlsx')
print('saved')

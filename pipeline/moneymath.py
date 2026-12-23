"""Money-math helpers. All numbers shown on screen must come from these
functions (or directly from a cited source), never from mental math."""
from decimal import Decimal, ROUND_HALF_UP


def payoff(balance, apr_pct, payment, max_months=1200):
    """Fixed monthly payment on a revolving balance. Interest = APR/12 on
    the balance each month (monthly compounding approximation)."""
    bal = Decimal(str(balance))
    r = Decimal(str(apr_pct)) / Decimal(100) / Decimal(12)
    pay = Decimal(str(payment))
    months, interest, paid = 0, Decimal(0), Decimal(0)
    while bal > 0:
        i = (bal * r).quantize(Decimal("0.01"), ROUND_HALF_UP)
        if pay <= i:
            raise ValueError("payment never covers interest")
        bal += i
        interest += i
        p = min(pay, bal)
        bal -= p
        paid += p
        months += 1
        if months > max_months:
            raise ValueError("too long")
    return {"months": months, "interest": float(interest), "total_paid": float(paid)}


def future_value_daily(amount_per_day, annual_rate_pct, years):
    """Deposit amount_per_day*365/12 monthly, compounded monthly."""
    m = Decimal(str(amount_per_day)) * Decimal(365) / Decimal(12)
    r = Decimal(str(annual_rate_pct)) / Decimal(100) / Decimal(12)
    bal = Decimal(0)
    for _ in range(int(years * 12)):
        bal = bal * (1 + r) + m
    return float(bal)


def amortize(principal, apr_pct, months):
    """Standard fixed-payment installment loan (e.g. a car loan): monthly rate
    APR/12, level payment P*r/(1-(1+r)^-n). Returns payment, total and interest
    (unrounded; round only for display)."""
    P = float(principal)
    r = float(apr_pct) / 100 / 12
    n = int(months)
    pay = P / n if r == 0 else P * r / (1 - (1 + r) ** -n)
    total = pay * n
    return {"payment": pay, "total_paid": total, "interest": total - P}


def months_to_target(monthly, annual_rate_pct, target):
    """Months of end-of-month deposits, compounded monthly at annual_rate/12,
    until the balance first reaches target."""
    r = float(annual_rate_pct) / 100 / 12
    bal, m = 0.0, 0
    while bal < target:
        bal = bal * (1 + r) + monthly
        m += 1
        if m > 2400:
            raise ValueError("too long")
    return m


def balance_after(monthly, annual_rate_pct, months):
    """Balance after `months` end-of-month deposits, compounded monthly."""
    r = float(annual_rate_pct) / 100 / 12
    bal = 0.0
    for _ in range(int(months)):
        bal = bal * (1 + r) + monthly
    return bal


def fv_monthly(annual_contribution, annual_rate_pct, years):
    """Invest annual_contribution/12 at the END of every month, growing at
    annual_rate_pct/12 per month (an EXAMPLE rate, never a promise).
    Returns the balance after `years` years (unrounded)."""
    m = float(annual_contribution) / 12
    r = float(annual_rate_pct) / 100 / 12
    bal = 0.0
    for _ in range(int(years * 12)):
        bal = bal * (1 + r) + m
    return bal


# ---- Social Security claiming math (Dec 2026). Ages in years; all amounts in
# today's dollars (COLA raises every claiming age by the same %, so it does not
# move the break-even age). Never a recommendation.
def ss_monthly(fra_benefit, pct_of_pia):
    """Monthly check at a claiming age, from SSA's % of the full-retirement-age amount."""
    return float(fra_benefit) * float(pct_of_pia) / 100


def ss_total(monthly, claim_age, to_age):
    """Total checks collected from claim_age up to (not including) to_age."""
    months = max(0, round((to_age - claim_age) * 12))
    return float(monthly) * months


def ss_breakeven(m_early, age_early, m_late, age_late):
    """Age (in years, to the month) when the later claim's running total first
    catches the earlier claim's running total."""
    m = round(age_late * 12)
    while ss_total(m_late, age_late, m / 12) < ss_total(m_early, age_early, m / 12):
        m += 1
        if m > 130 * 12:
            raise ValueError("never")
    return m / 12


def ss_invested(monthly, claim_age, to_age, annual_rate_pct):
    """Balance if every check from claim_age is invested at the end of each
    month at an EXAMPLE annual_rate/12, until to_age."""
    return balance_after(monthly, annual_rate_pct, max(0, round((to_age - claim_age) * 12)))


def ss_breakeven_invested(m_early, age_early, m_late, age_late, annual_rate_pct):
    """Like ss_breakeven, but both streams are invested at the same example rate."""
    m = round(age_late * 12)
    while ss_invested(m_late, age_late, m / 12, annual_rate_pct) < ss_invested(m_early, age_early, m / 12, annual_rate_pct):
        m += 1
        if m > 130 * 12:
            return None
    return m / 12


if __name__ == "__main__":
    import json
    out = {p: payoff(1000, 22.36, p) for p in (1000, 100, 50, 35)}
    print(json.dumps(out, indent=1))


# ---- Backdoor Roth IRA math (Dec 2026): IRS Form 8606, Part I lines 5-14 and Part II lines 16-18
# (the "pro-rata rule", Internal Revenue Code section 408(d)(2)). Never a recommendation.
def pro_rata(basis, year_end_value, converted, other_distributions=0.0):
    """Taxable and nontaxable parts of a traditional-to-Roth conversion, the way Form 8606 figures them.

    basis               after-tax (nondeductible) dollars in ALL of a person's traditional, SEP and SIMPLE IRAs (line 5)
    year_end_value      value of ALL those IRAs on December 31 of the conversion year, after the conversion (line 6)
    converted           net amount converted to Roth IRAs during the year (line 8)
    other_distributions other distributions from those IRAs during the year (line 7)

    line 9 = 6 + 7 + 8; line 10 = line 5 / line 9 (not above 1); line 11 = line 8 x line 10 (nontaxable part of the
    conversion); line 18 = line 8 - line 11 (taxable part); line 14 = basis left for later years.
    """
    b, v, c, d = float(basis), float(year_end_value), float(converted), float(other_distributions)
    line9 = v + d + c
    ratio = 1.0 if line9 <= 0 else min(1.0, b / line9)
    nontax_conv = c * ratio
    nontax_dist = d * ratio
    return {"pot": line9, "ratio": ratio, "nontaxable": nontax_conv, "taxable": c - nontax_conv,
            "taxable_pct": (0.0 if c == 0 else (c - nontax_conv) / c * 100), "basis_left": b - nontax_conv - nontax_dist}


def tax_at(amount, rate_pct):
    """Tax on `amount` at one flat EXAMPLE rate (a label on screen says it is an example)."""
    return float(amount) * float(rate_pct) / 100


def compound(start, returns_pct):
    """Value of `start` after earning each yearly return in turn (returns in percent)."""
    v = float(start)
    for r in returns_pct:
        v *= 1 + r / 100.0
    return v


def cagr_pct(start, end, years):
    """Compound annual growth rate in percent."""
    return ((float(end) / float(start)) ** (1.0 / years) - 1) * 100


def count_down(returns_pct):
    """How many of the yearly returns are below zero."""
    return sum(1 for r in returns_pct if r < 0)


def count_down_up(a_pct, b_pct):
    """How many years series a fell while series b rose (same years, same order)."""
    return sum(1 for x, y in zip(a_pct, b_pct) if x < 0 and y > 0)


def count_both_down(a_pct, b_pct):
    """How many years both series fell."""
    return sum(1 for x, y in zip(a_pct, b_pct) if x < 0 and y < 0)


def real_value(nominal, cpi_then, cpi_base):
    """Nominal value expressed in the buying power of the base date: nominal / (cpi_then / cpi_base)."""
    return float(nominal) / (float(cpi_then) / float(cpi_base))


def years_under_water(values, start_index=0):
    """Starting from values[start_index], how many steps until the series is back at or above that level
    (None if it never is)."""
    level = values[start_index]
    for k in range(start_index + 1, len(values)):
        if values[k] >= level:
            return k - start_index
    return None


def windows_behind(a_values, b_values, width):
    """Rolling windows of `width` steps over two value series that share a starting point (index 0 = start):
    in how many did b grow more than a? Returns [windows where b grew more, number of windows]."""
    n = len(a_values) - width
    k = sum(1 for i in range(n) if b_values[i + width] / b_values[i] > a_values[i + width] / a_values[i])
    return [k, n]


def lowest(values):
    """[index, value] of the lowest value in a series."""
    i = min(range(len(values)), key=lambda k: values[k])
    return [i, values[i]]


def annualize(weekly, weeks=52):
    """A weekly amount times the paid weeks in a year (52 unless told otherwise)."""
    return weekly * weeks


def pct_more(a, b):
    """How much bigger a is than b, in percent."""
    return (a / b - 1) * 100


def pct_of(a, b):
    """a as a percent of b."""
    return a / b * 100


def mean(values):
    """Arithmetic average."""
    return sum(values) / len(values)


def median(values):
    """Middle value (the average of the two middle values when the count is even)."""
    s = sorted(values)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def count_below(values, x):
    """How many of the values are under x."""
    return sum(1 for v in values if v < x)


def spread(values):
    """Largest value minus smallest value."""
    return max(values) - min(values)

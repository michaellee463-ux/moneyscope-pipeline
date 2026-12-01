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


if __name__ == "__main__":
    import json
    out = {p: payoff(1000, 22.36, p) for p in (1000, 100, 50, 35)}
    print(json.dumps(out, indent=1))

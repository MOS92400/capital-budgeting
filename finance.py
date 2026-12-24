"""Capital budgeting: decide whether a company should invest in a project.

Everything here works on plain numbers, so you can read it and check it by hand.
"""


def npv(rate, flows):
    """Net present value. flows[0] is today (usually negative: you pay)."""
    if rate <= -1:
        raise ValueError("A discount rate of -100% or less has no meaning.")
    return sum(f / (1 + rate) ** t for t, f in enumerate(flows))


def irr(flows, low=-0.9999, high=10.0):
    """The rate that makes the NPV zero, found by cutting the range in half."""
    if len(flows) < 2:
        raise ValueError("Give at least two cash flows.")
    a, b = npv(low, flows), npv(high, flows)
    if a * b > 0:
        return None  # No sign change: there is no single answer in this range.
    for _ in range(200):
        mid = (low + high) / 2
        if npv(low, flows) * npv(mid, flows) <= 0:
            high = mid
        else:
            low = mid
    return (low + high) / 2


def payback(flows):
    """Years until the money comes back, counting part of a year."""
    total = flows[0]
    for year, f in enumerate(flows[1:], 1):
        if total + f >= 0:
            return year - 1 + (-total / f if f else 0)
        total += f
    return None


def discounted_payback(rate, flows):
    """Same, but each year is worth less than the one before. Can be None."""
    return payback([f / (1 + rate) ** t for t, f in enumerate(flows)])


def profitability_index(rate, flows):
    """Value created per unit invested today. Above 1 means the project adds value."""
    cost = -flows[0]
    if cost <= 0:
        raise ValueError("The first cash flow must be the money you pay out.")
    return npv(rate, [0] + list(flows[1:])) / cost


def straight_line(cost, salvage, life):
    if life <= 0:
        raise ValueError("The life must be at least one year.")
    return (cost - salvage) / life


def operating_flow(sales, costs, depreciation, tax):
    """Cash from running the project for one year.

    Depreciation is not a payment, but it lowers the tax, so it comes back here.
    """
    profit = (sales - costs - depreciation) * (1 - tax)
    return profit + depreciation


def project_flows(cost, life, sales, costs, tax, salvage=0.0, working_capital=0.0):
    """Build the whole cash flow table of a simple project."""
    dep = straight_line(cost, salvage, life)
    year = operating_flow(sales, costs, dep, tax)
    flows = [-cost - working_capital] + [year] * life
    # At the end you sell the equipment and get the working capital back.
    flows[-1] += salvage * (1 - tax) + working_capital
    return flows


def break_even_sales(fixed, price, variable):
    """Units to sell before the project stops losing money (accounting view)."""
    if price <= variable:
        raise ValueError("The price must be above the cost of one more unit.")
    return fixed / (price - variable)


def sensitivity(base, change, rate, **kwargs):
    """How much the NPV moves when one input changes by `change` (such as 0.1 for +10%)."""
    out = {}
    # Only the money inputs move. The life and the tax rate are not percentages of a price.
    for name in ("cost", "sales", "costs", "salvage", "working_capital"):
        if name not in base:
            continue
        value = base[name]
        for direction in (-1, 1):
            case = dict(base, **{name: value * (1 + direction * change)})
            out[(name, direction)] = npv(rate, project_flows(**case, **kwargs))
    return out

"""Prints the decision table for one project. Change the numbers and run it again."""
from finance import *

RATE = 0.12
PROJECT = dict(cost=250000, life=6, sales=152000, costs=78000, tax=0.225,
               salvage=25000, working_capital=15000)
PRICE, VARIABLE, FIXED = 40.0, 22.0, 32000.0


def main():
    flows = project_flows(**PROJECT)
    value = npv(RATE, flows)
    rate = irr(flows)
    print(f"Cost of capital: {RATE:.1%}\n")
    print("Year  Cash flow      Present value")
    for year, f in enumerate(flows):
        print(f"{year:>4}  {f:>10,.0f}  {f / (1 + RATE) ** year:>16,.0f}")
    print(f"\nNPV               {value:>12,.0f}")
    print(f"IRR               {rate:>11.1%}" if rate else "IRR                 none")
    print(f"Profitability     {profitability_index(RATE, flows):>12.2f}")
    print(f"Payback (years)   {payback(flows):>12.2f}")
    slow = discounted_payback(RATE, flows)
    print(f"Discounted        {slow:>12.2f}" if slow else "Discounted         never")
    print(f"Break-even units  {break_even_sales(FIXED, PRICE, VARIABLE):>12,.0f}")
    print("\nAccept it." if value > 0 else "\nReject it: it destroys value at this rate.")

    print("\nIf one input is 10% off, the NPV becomes:")
    out = sensitivity({k: v for k, v in PROJECT.items()}, 0.10, RATE)
    for name in ("sales", "costs", "cost", "salvage"):
        low, high = out[(name, -1)], out[(name, 1)]
        print(f"  {name:<16} -10%: {low:>10,.0f}   +10%: {high:>10,.0f}")
    print("\nThe input with the widest gap is the one to check again before deciding.")


if __name__ == "__main__":
    main()

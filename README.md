# Capital budgeting

[![tests](https://github.com/MOS92400/capital-budgeting/actions/workflows/tests.yml/badge.svg)](https://github.com/MOS92400/capital-budgeting/actions/workflows/tests.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A company has 250,000 and one idea. Should it spend the money? This is the question
corporate finance answers, and this project does the arithmetic behind the answer.

```
python3 report.py
```

It prints the cash flow of every year, then the five numbers a finance committee asks for:

- **NPV**: what the project adds to the value of the company today. Above zero, accept it.
- **IRR**: the rate at which the project just breaks even. Compare it with the cost of capital.
- **Profitability index**: value created per unit invested.
- **Payback**: years until the money comes back, with and without discounting.
- **Break-even**: units to sell before the project stops losing money.

Then it runs a sensitivity check: each input moves by 10% and you see what happens to the
NPV. The input with the widest gap is the risky one.

## Why the numbers are built this way

Depreciation is not a payment, so it is added back after the tax is computed. Working
capital goes out at the start and comes back at the end. The salvage value is taxed.
These three points are where most answers go wrong.

## Running the tests

```
python3 -m unittest -v
```

The tests check the formulas against values you can verify by hand: 100 next year at 10%
is 90.91 today, an IRR of 100% doubles your money in a year, and a project that never pays
has no IRR at all.

## Limits

Straight-line depreciation, one tax rate, the same cash flow every year. Real projects
have none of that. This is a teaching model, not advice about your money.

## About this project

Part of a set of open projects covering one university subject each, listed at
[subjects explained](https://github.com/MOS92400/subjects-explained). Field: Corporate finance.
Written in plain Python with no dependencies, so it runs anywhere Python runs.

**Keywords:** corporate finance, capital budgeting, NPV, IRR, payback period, discounted cash flow, sensitivity analysis, break-even, finance coursework, python, no dependencies.

## License

MIT. See [LICENSE](LICENSE).

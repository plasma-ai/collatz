"""Exact modular evidence for the two-run absolute-price refutation.

Run: uv run --no-sync python wiki/theory/models_computation/L11230_zero_slack_absolute_price/evidence/main.py
Domain: every binary lift from precision 4 through 84, with the eight
specified witness precisions. Integers only; no enormous source is
materialized. Runtime below one second. The infinite family rests on
the written lifting proof, not this finite check.
"""
from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ArithmeticError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    p, q, W = 243, 128, 14277
    require(W == 3 * 4759 and W % 2 == 1 and W % 9 == 3, 'root cofactor')
    require(q * W % 115 == 106 and pow(q, 44, 115) == 1, 'full native chart')
    require((3**220 - 1) % 32 == 16, 'exact lifting increment valuation')
    require((p * W + 1) % 16 == 0, 'initial binary lift')
    h = 0
    rows = []
    for K in range(5, 85):
        choices = [v for v in (h, h + 2**(K - 5))
                   if (pow(p, 1 + 44 * v, 2**K) * W + 1) % 2**K == 0]
        require(len(choices) == 1, 'unique next-bit lift')
        h = choices[0]
        m = 1 + 44 * h
        require(pow(q, m, 115) * W % 115 == 106, 'unchanged full chart in this prefix')
        require(pow(q, m + 1, 9) * W % 9 in (3, 6), 'zero-label predecessor excluded')
        require((pow(q, m + 1, 3) * W - 115) % 3 != 0, 'one-label predecessor excluded')
        require((pow(p, m, 2**K) * W + 1) % 2**K == 0, 'second native run conductor')
        if K in (7, 14, 21, 28, 42, 56, 70, 84):
            rows.append(dict(K=K, m=m, second_run=K // 7))
    require(rows[1]['m'] == 11265, 'retained concrete witness')
    print(rows)
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())

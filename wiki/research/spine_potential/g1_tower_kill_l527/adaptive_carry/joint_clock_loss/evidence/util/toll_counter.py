"""Exact counterfamily to the raw toll-only bound, with the corrected charge."""

from checks import require
import sys
from math import gcd
from pathlib import Path


from chain import chain, grouping_data, out, v2, v3


def check(t):
    require(t >= 2 and t % 2 == 0, 'toll_counter: t >= 2 and t % 2 == 0')
    M = 8 * 3 ** (t - 1) - 1
    ch = chain([1, 1, 1], [[0, 0], [0]], M)
    require(ch["banks"] == [M, 3 ** t, (3 ** (t + 1) + 1) // 4], "toll_counter: ch['banks'] == [M, 3 ** t, (3 ** (t + 1) + 1) // 4]")
    require(ch["A"] == [3, 1] and ch["K"] == 5, "toll_counter: ch['A'] == [3, 1] and ch['K'] == 5")
    y0 = ch["terms"][0] + ch["terms"][1]
    y1 = ch["terms"][2]
    require(y0 == 8 * 3 ** (t + 1) and y1 == 8, 'toll_counter: y0 == 8 * 3 ** (t + 1) and y1 == 8')
    g = grouping_data(ch["terms"], [[0, 1], [2]])
    common = gcd(y0, y1)
    require(common == 8 and out(common) == 1, "exact common dyadic and outside parts")
    require((1 << v2(common)) * out(y0) * out(y1) == 8,
            "exact multiplicative raw budget")
    # The proposed raw bound is B_raw >= log2 M: exp2 B_raw=8 < M.
    require(M > 8, 'toll_counter: M > 8')
    # The uncharged bank-group ternary valuation is t+1, versus toll charge 1.
    require(v3(y0) == t + 1 and sum(v3(a) for a in ch["A"]) == 1, "toll_counter: v3(y0) == t + 1 and sum((v3(a) for a in ch['A'])) == 1")
    # Verify direct shortcut orbit too.
    x = 2 * M - 1
    values = [x]
    for bit in [1, 0, 0, 1, 0, 1, 0]:
        require(x % 2 == bit, 'toll_counter: x % 2 == bit')
        x = (3*x+1)//2 if bit else x//2
        values.append(x)
    return dict(t=t, M=M, banks=ch["banks"], terms=ch["terms"],
                raw_budget_power=8, proposed_lower_power=M,
                bank_ternary_valuation=v3(y0), toll_ternary_charge=1,
                orbit=values)


if __name__ == "__main__":
    for t in [2, 4, 6, 20, 100]:
        print(check(t))

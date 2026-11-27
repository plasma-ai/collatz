"""Finite test of differencing equal-multiplier mixed return families.

Closed blocks start and end at reserve 9, 1..3 returns, all intervening
reserves 2..12. Keep every A/B choice, compose exactly, and normalize by
gcd(g, all constant differences). Integrality and guards are separate.
"""
from collections import defaultdict
from itertools import product
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
import mixed


def require(ok, message):
    mixed.require(ok, message)


def compose(rs, letters):
    g, d, f = 1, 0, 0
    for r, s, letter in zip(rs, rs[1:], letters):
        gg, dd, ff = ((3*9**r, 3, 3*s+3) if letter == "A"
                      else (81*9**r, 129, 3*s+8))
        g, d, f = gg*g, gg*d+dd*2**f, f+ff
    return g, d, f


def main():
    groups = defaultdict(list)
    for count in (1, 2, 3):
        for interior in product(range(2, 13), repeat=count-1):
            rs = (9,)+interior+(9,)
            for letters in product("AB", repeat=count):
                g, d, f = compose(rs, letters)
                groups[g, f].append((rs, "".join(letters), d))
    rows = []
    witnesses = []
    for (g, f), words in sorted(groups.items(), key=lambda item: (item[0][1], item[0][0])):
        if len(words) < 2:
            continue
        d0 = words[0][2]
        divisor = g
        for _, _, d in words:
            divisor = gcd(divisor, d-d0)
        spread = (max(w[2] for w in words)-min(w[2] for w in words))//divisor
        valuation = mixed.vp(divisor, 3)
        rows.append(dict(g=str(g), f=f, family=len(words), v3_divisor=valuation,
                         normalized_spread=str(spread),
                         spread_over_g_bits=spread.bit_length()-g.bit_length(),
                         words=[dict(rs=rs, letters=letters, d=str(d)) for rs, letters, d in words]))
        # First-test complete admission for a sample per family (both-prime CRT).
        for rs, letters, _ in (words[0], words[-1]):
            src = mixed.make_source(list(rs), list(letters))
            require(src["a"] == g and src["e"] == f, "composed source equality")
        if len(witnesses) < 3:
            # Three consecutive blocks: after the first, divide all differences
            # by divisor exactly as in Proposition N. Decode all literal states.
            choices = [words[0], words[-1], words[0]]
            rs = [9]
            letters = []
            for rr, ll, _ in choices:
                rs.extend(rr[1:])
                letters.extend(ll)
            result = mixed.replay(rs, letters)
            src = mixed.make_source(rs, letters)
            step_count = len(words[0][1])
            require(all(len(w[1]) == step_count for w in choices), "common block length")
            ts = [src["ts"][j*step_count] for j in range(4)]
            w1, rem1 = divmod(ts[2]-ts[1], divisor)
            w2, rem2 = divmod(ts[3]-ts[2], divisor)
            require(rem1 == rem2 == 0, "general common-factor differences")
            digit = (choices[2][2]-choices[1][2])//divisor
            require(2**f*w2 == g*w1+digit, "general difference recurrence")
            witnesses.append(dict(rs=rs, letters="".join(letters), source=result["source"],
                                  R=result["R"], companion=result["companion"],
                                  W1=str(w1), W2=str(w2), digit=str(digit)))
    output = dict(total_words=sum(map(len, groups.values())), total_groups=len(groups),
                  nontrivial_groups=len(rows), rows=rows, witnesses=witnesses)
    (OUTPUT / "equal_families.json").write_text(json.dumps(output, indent=2)+"\n")
    print({k: output[k] for k in ("total_words", "total_groups", "nontrivial_groups")})
    print("largest families", sorted(((r["family"], r["f"], r["v3_divisor"],
                                             r["spread_over_g_bits"]) for r in rows), reverse=True)[:8])
    print("digit range >= g", sum(int(r["normalized_spread"]) >= int(r["g"]) for r in rows))
    print("complete replays", len(witnesses))


if __name__ == "__main__":
    main()

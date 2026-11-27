"""Formal bounded-depth control with polynomial homogeneous growth.

The word is explicit and integer comparisons choose all blocks. This is not
claimed to be the parity word of a positive ordinary integer.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def need(p, text):
    if not p:
        raise ArithmeticError(text)


def test(count):
    a, b = F(9, 8), F(3, 4)
    need((F(17, 16)**5) < a**4, "target grows more slowly than A")
    p = F(1)
    word = [1, 1, 0] * 3
    choices = []
    for m in range(count):
        target4 = F((m+17)**5, 16**5)
        chosen = p**4 <= target4
        block = [1, 1, 0] if chosen else [1, 0]
        choices.append("A" if chosen else "B")
        word.extend(block)
        p *= a if chosen else b
        need(b**4 * target4 < p**4 <= a**4 * target4, "polynomial envelope")
    # Exact prefixes of the formal positive affine orbit starting at 1.
    x = F(1)
    P, c = F(1), F(0)
    min_p = F(1)
    max_depth = 0
    depth = 0
    for bit in word:
        if bit:
            c += F(1, 3) / P
            P *= F(3, 2)
            x = (3*x+1)/2
            depth += 1
            max_depth = max(max_depth, depth)
        else:
            P /= 2
            x /= 2
            depth = 0
        need(x == P*(1+c), "one formal affine orbit")
        need(x > 1, "formal prefix expansion")
        min_p = min(min_p, P)
    need(max_depth == 2, "bounded full future run depth")
    need(P == a**3*p, "exact prefix homogeneous factor")
    return dict(blocks=count, length=len(word), A=choices.count("A"),
                B=choices.count("B"), P=str(P), real_carry=str(c),
                formal_endpoint=str(x), max_run=max_depth,
                no_ordinary_address_asserted=True)


results = [test(m) for m in (16, 64, 256, 1024)]
path = Path(__file__).resolve().parents[1]/"output/clock_control.json"
path.write_text(json.dumps(results, indent=2)+"\n")
for r in results:
    print({k:r[k] for k in ("blocks", "length", "A", "B", "max_run")})
print("polynomial-growth full-envelope formal control passes")

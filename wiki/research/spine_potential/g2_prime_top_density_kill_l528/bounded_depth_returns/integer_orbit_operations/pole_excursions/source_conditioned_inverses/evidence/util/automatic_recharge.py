"""Original B carry forces a paid two-odd recharge beyond cycle contact.

The three exact collision words are reconstructed, then literal originals
are checked. Varying q changes n; q=1089 uses the unchanged retained n.
"""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

from checks import need

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"
BASE = OWNER.parents[1]
spec = importlib.util.spec_from_file_location(
    "arithmetic", BASE / "witness_charges/evidence/util/arithmetic.py"
)
ar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ar)
B, U = (ar.W["B"], ar.W["U"])
H = ar.whole(0)[0][36 + 65 * 11 :]
H += ar.burst(-208, 134)[0] + ar.burst(-44, 200)[0]
H = H[:348]
ell, A, C = ar.data(H)
need(ell == 348, "automatic_recharge: ell == 348")
CB = ar.data(B)[2]
need(
    CB + 17 * 2**36 == 3**16 * 30859,
    "automatic_recharge: CB + 17 * 2 ** 36 == 3 ** 16 * 30859",
)
need(B.startswith("1" * 12), "automatic_recharge: B.startswith('1' * 12)")
z = F(-17 * 3**A + C, 2**ell)
rows = json.loads((OWNER / "assets/contacts.json").read_text())
words = {}
for delta in (-9, -7, -5):
    row = next(
        (
            r
            for r in rows
            if r["l"] == 348 and r["c"] == -1 and (r["a_alt"] - A == delta)
        )
    )
    K = row["K"] + 1
    need(K == 346, "automatic_recharge: K == 346")
    av = A + delta
    target = int(z * 2**K) + 3**av
    bits = []
    for i in range(K):
        bit = target % 2
        if bit:
            target -= 3 ** (av - 1)
            av -= 1
        target //= 2
        bits.append(str(bit))
    V = "".join(bits)
    need(
        target == av == 0 and V.count("1") == A + delta,
        "automatic_recharge: target == av == 0 and V.count('1') == A + delta",
    )
    lv, av, cv = ar.data(V)
    need(
        F(-(3**av) + cv, 2**lv) == z,
        "automatic_recharge: F(-3 ** av + cv, 2 ** lv) == z",
    )
    need(
        V == json.loads((OWNER / "assets/refill_words.json").read_text())[str(delta)],
        "automatic_recharge: V == json.loads((OWNER / 'assets/refill_words.json').read_text())[str(delta)]",
    )
    words[delta] = V


def run(x, word):
    for e in word:
        need(x > 0 and x % 2 == int(e), "automatic_recharge: x > 0 and x % 2 == int(e)")
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x


fixture = next(
    (
        f
        for f in json.loads(
            (BASE / "ancestor_bridges/evidence/assets/fixtures.json").read_text()
        )
        if f.get("p") == 1024
    )
)
tests = []
for q in list(range(13)) + [65, 1089]:
    W = B + U * q + H
    L, O, CW = ar.data(W)
    if q == 1089:
        n = int(fixture["n_hex"], 16)
    else:
        mod = 2**L
        n = -CW * pow(3**O, -1, mod) % mod
        n += mod * ((6 - n) * pow(mod, -1, 103) % 103)
    need(n % 103 == 6 and n >= 4095, "automatic_recharge: n % 103 == 6 and n >= 4095")
    X = run(n, W)
    b = F(2187 * n + 30859, 2 ** (36 + 11 * q))
    need(
        b.denominator == 1 and b > 0 and b.numerator % 3,
        "automatic_recharge: b.denominator == 1 and b > 0 and b.numerator % 3",
    )
    b = int(b)
    delta = (-5, -9, -7)[q % 3]
    need(
        (delta - 2 * q - 1) % 6 == 0, "automatic_recharge: (delta - 2 * q - 1) % 6 == 0"
    )
    j = 7 * q + 16 - delta
    ancestor = 2 ** (j - 2) * b - 1
    need(ancestor % 9 == 4, "automatic_recharge: ancestor % 9 == 4")
    new = (8 * ancestor - 5) // 9
    need(0 < new < ancestor < n, "automatic_recharge: 0 < new < ancestor < n")
    V = words[delta]
    need(
        run(ancestor, "1" * j + V) == X,
        "automatic_recharge: run(ancestor, '1' * j + V) == X",
    )
    need(
        run(new, "110" + "1" * j + V) == X,
        "automatic_recharge: run(new, '110' + '1' * j + V) == X",
    )
    ratio = F(3**O, 2**L) / F(3 ** (j + V.count("1") + 2), 2 ** (j + len(V) + 3))
    need(
        ratio == F(3**5, 2 ** (19 + delta + 4 * q)),
        "automatic_recharge: ratio == F(3 ** 5, 2 ** (19 + delta + 4 * q))",
    )
    need(ratio <= F(243, 16384), "automatic_recharge: ratio <= F(243, 16384)")
    need(
        j + V.count("1") == 7 * q + 16 + A,
        "automatic_recharge: j + V.count('1') == 7 * q + 16 + A",
    )
    need(
        F(9, 8) * F(-13, 9) + F(5, 8) == -1,
        "automatic_recharge: F(9, 8) * F(-13, 9) + F(5, 8) == -1",
    )
    need(
        9 * new - 5 - 8 * ancestor == -10,
        "automatic_recharge: 9 * new - 5 - 8 * ancestor == -10",
    )
    need(
        25 * new + 7 - 8 * ancestor == 16 * new + 2,
        "automatic_recharge: 25 * new + 7 - 8 * ancestor == 16 * new + 2",
    )
    tests.append(
        {
            "q": q,
            "delta": delta,
            "n_bits": n.bit_length(),
            "new_bits": new.bit_length(),
            "ancestor_mod9": ancestor % 9,
            "new_original_less_than_n": True,
            "literal_merge": True,
            "ratio_numerator": 243,
            "ratio_denominator_power2": 19 + delta + 4 * q,
            "new_shadow": "-13/9",
        }
    )
result = {
    "H_odds": A,
    "collision_words": {str(k): v for k, v in words.items()},
    "original_carry_quotient": 30859,
    "tests": tests,
}
(HERE / "automatic_recharge.json").write_text(json.dumps(result, indent=2) + "\n")
print(
    json.dumps(
        {"tests": len(tests), "H_odds": A, "maximum_ratio": "243/16384", "rows": tests}
    )
)

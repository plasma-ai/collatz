"""Exact constants and controls for the nonrepeating native-prefix bound."""

import json
from fractions import Fraction as F
from pathlib import Path

from checks import need

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"
ASSETS = OWNER.parents[1] / "ancestor_bridges/evidence/assets"
data = json.loads((ASSETS / "shadow.json").read_text())
w = F(int(data["shadow_numerator_hex"], 16), int(data["shadow_denominator_hex"], 16))
K = w.denominator.bit_length() - 1
C = F(3, 2) ** 512
bound = C * (abs(w) + F(3, 2) ** K - 1)
PU = F(3**7, 2**11)
original = F(3 ** (23 + 1365), 2 ** (36 + 2239 + 14))
lo, hi = (0, 1)
while original * PU**hi <= bound:
    hi *= 2
while hi - lo > 1:
    mid = (lo + hi) // 2
    if original * PU**mid > bound:
        hi = mid
    else:
        lo = mid
need(hi == 18001, "acyclic_bound: hi == 18001")
need(
    original * PU ** (hi - 1) <= bound < original * PU**hi,
    "acyclic_bound: original * PU ** (hi - 1) <= bound < original * PU ** hi",
)
repetitions = 4096
need(PU**repetitions > C, "acyclic_bound: PU ** repetitions > C")
x, word = (-17, "")
for _ in range(11):
    word += str(x % 2)
    x = (3 * x + 1) // 2 if x % 2 else x // 2
need(
    x == -17 and word.count("1") == 7,
    "acyclic_bound: x == -17 and word.count('1') == 7",
)
need(
    5**40 < 2**55 * 3**24 and 3**24 < 2**39 < 5**24,
    "acyclic_bound: 5 ** 40 < 2 ** 55 * 3 ** 24 and 3 ** 24 < 2 ** 39 < 5 ** 24",
)
checks = 0
for k in range(1, 15):
    words = set()
    for x0 in range(1, 1 + (1 << k)):
        x, a, code = (x0, 0, 0)
        for i in range(k):
            e = x % 2
            code |= e << i
            a += e
            x = (3 * x - 1) // 2 if e else x // 2
        need(1 <= x <= 3**a, "acyclic_bound: 1 <= x <= 3 ** a")
        need(code not in words, "acyclic_bound: code not in words")
        words.add(code)
        checks += 1
result = {
    "K": K,
    "first_padding_q_forced_to_have_a_negative_cycle": hi,
    "known_cycle_phases_excluded_by_check_bridge": 15,
    "acyclic_constant": "(3/2)^512",
    "cycle_countercontrol_repetitions": repetitions,
    "signed_parity_words_checked": checks,
    "five_multiplier_endpoint_inequality_fails": True,
}
(HERE / "acyclic_bound.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))

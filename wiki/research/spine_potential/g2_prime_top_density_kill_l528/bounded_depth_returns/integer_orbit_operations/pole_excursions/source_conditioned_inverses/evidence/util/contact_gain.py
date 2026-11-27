"""Exact gain, full original guards, primitive cofactor and tail persistence."""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
from time import monotonic

from checks import need

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"
BASE = OWNER.parents[1]
spec = importlib.util.spec_from_file_location(
    "held_arithmetic", BASE / "witness_charges/evidence/util/arithmetic.py"
)
ar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ar)


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def run(x, word):
    for bit in word:
        need(x > 0 and x % 2 == int(bit), "contact_gain: x > 0 and x % 2 == int(bit)")
        x = step(x)
    return x


def period(c):
    x, word = (c, "")
    while True:
        word += str(x % 2)
        x = step(x)
        if x == c:
            return word


def val3(x):
    need(x, "contact_gain: x")
    e = 0
    while x % 3 == 0:
        x //= 3
        e += 1
    return e


def decode(total, count, length):
    word = ""
    while length:
        need(
            total >= 0 and 0 <= count <= length,
            "contact_gain: total >= 0 and 0 <= count <= length",
        )
        bit = total % 2
        if bit:
            need(count, "contact_gain: count")
            total -= 3 ** (count - 1)
            count -= 1
        total //= 2
        word += str(bit)
        length -= 1
    need(total == count == 0, "contact_gain: total == count == 0")
    return word


def scale(a, length):
    return F(3) ** a / F(2) ** length


def best_recharge(x):
    """All inverse E^h O^k blocks that improve the multiplier.

    h >= bit_length(x) cannot give gain > 1; see the owning contact-accounting and shadow-quota proofs. Modular
    screening is exact: a residue nonzero modulo 3^128 has k < 128.
    """
    modulus = 3**128
    need(3**127 < 2**202, "contact_gain: 3 ** 127 < 2 ** 202")
    residue = x % modulus
    best, certificate = (F(1), (0, 0, x))
    for h in range(x.bit_length()):
        z = (residue + 1) % modulus
        if h < 75 or z == 0:
            k = val3((x << h) + 1) if z == 0 else val3(z)
            gain = scale(k, h + k)
            if gain > best:
                target = (1 << k) * ((x << h) + 1) // 3**k - 1
                need(target > 0, "contact_gain: target > 0")
                need(
                    run(target, "1" * k + "0" * h) == x,
                    "contact_gain: run(target, '1' * k + '0' * h) == x",
                )
                best, certificate = (gain, (h, k, target))
        residue = 2 * residue % modulus
    return (best, certificate)


def continue_original(x, unused):
    """Follow actual greedy inverses, recording the first source-dependent digit."""
    start = x
    odds = evens = 0
    seen = set()
    forward_word = ""
    first = best = None
    while x not in seen and evens < 512:
        seen.add(x)
        if x % 3 == 0:
            break
        used_even = x % 3 == 1
        if used_even:
            x *= 2
            evens += 1
        k = val3(x + 1)
        need(k > 0, "contact_gain: k > 0")
        x = 2**k * ((x + 1) // 3**k) - 1
        odds += k
        forward_word = "1" * k + ("0" if used_even else "") + forward_word
        need(
            run(x, forward_word) == start, "contact_gain: run(x, forward_word) == start"
        )
        gain = scale(odds, odds + evens)
        if odds > unused:
            record = {
                "new_odds": odds,
                "new_evens": evens,
                "gain": str(gain),
                "ancestor_bits": x.bit_length(),
                "smaller_than_contact_ancestor": x < start,
                "forward_word": forward_word,
            }
            if first is None:
                first = record
            if best is None or gain > F(best["gain"]):
                best = record
    return {
        "first_source_digit": first,
        "best_after_source_digit": best,
        "total_odds": odds,
        "total_evens": evens,
        "end": "divisible_by_3" if x % 3 == 0 else "repeat" if x in seen else "cap",
    }


started = monotonic()
fixture = next(
    (
        f
        for f in json.loads(
            (BASE / "ancestor_bridges/evidence/assets/fixtures.json").read_text()
        )
        if f.get("p") == 1024
    )
)
n = int(fixture["n_hex"], 16)
q = 1089
B, U = (ar.W["B"], ar.W["U"])
x_entry = run(n, B)
x = run(x_entry, U * q)
e = val3(x_entry + 17)
b = (x_entry + 17) // ((1 << 11 * q) * 3**e)
need(
    x_entry + 17 == (1 << 11 * q) * 3**e * b and b > 0 and b % 3,
    "contact_gain: x_entry + 17 == (1 << 11 * q) * 3 ** e * b and b > 0 and b % 3",
)
need(x + 17 == 3 ** (7 * q + e) * b, "contact_gain: x + 17 == 3 ** (7 * q + e) * b")
H = ar.whole(0)[0][len(B) + 65 * len(U) :]
for pole, h in [(-208, 134), (-44, 200)]:
    H += ar.burst(pole, h)[0]
for pole, h, _ in json.loads(
    (BASE / "ancestor_bridges/evidence/assets/cycles.json").read_text()
)[0]["blocks"][:-1]:
    H += ar.burst(pole, h)[0]
need(len(H) == 2239, "contact_gain: len(H) == 2239")
rows = json.loads((OWNER / "assets/contacts.json").read_text())
P_s = scale(B.count("1"), len(B))
out = []
chosen = None
for row in rows:
    ell, c = (row["l"], row["c"])
    A = H[:ell].count("1")
    C = ar.data(H[:ell])[2]
    z = F(3**A * -17 + C, 1 << ell)
    k = row["K"] + 1
    av = row["a_alt"]
    need(
        (z * (1 << k)).denominator == 1, "contact_gain: (z * (1 << k)).denominator == 1"
    )
    V = decode(int(z * (1 << k)) - 3**av * c, av, k)
    wc = period(c)
    o, L = (wc.count("1"), len(wc))
    delta, d = (av - A, ell - k)
    contact = 7 * q + e - delta
    need(contact >= 0, "contact_gain: contact >= 0")
    j, r = divmod(contact, o)
    ancestor_f = c + F(2) ** (L * j - d) * 3**r * b
    need(
        ancestor_f.denominator == 1 and ancestor_f > 0,
        "contact_gain: ancestor_f.denominator == 1 and ancestor_f > 0",
    )
    ancestor = int(ancestor_f)
    end = run(x, H[:ell])
    need(
        run(ancestor, wc * j + V) == end,
        "contact_gain: run(ancestor, wc * j + V) == end",
    )
    direct = P_s * scale(7 * q + A, 11 * q + ell) / scale(o * j + av, L * j + k)
    generic = P_s * F(3) ** (r - e) * F(2) ** (L * j - 11 * q - d)
    need(direct == generic, "contact_gain: direct == generic")
    need(
        direct / P_s == F(ancestor - c, x_entry + 17),
        "contact_gain: direct / P_s == F(ancestor - c, x_entry + 17)",
    )
    if o == 1:
        simplified = P_s * F(2) ** (-4 * q - d - delta) * F(2, 3) ** e
        need(direct == simplified, "contact_gain: direct == simplified")
    if o == 2:
        need(
            (direct / P_s) ** 2
            == F(2) ** (-q - 3 * delta - 2 * d) * F(9, 8) ** (r - e),
            "contact_gain: (direct / P_s) ** 2 == F(2) ** (-q - 3 * delta - 2 * d) * F(9, 8) ** (r - e)",
        )
    if o == 7:
        m = q - j
        need(m == -((e - delta) // 7), "contact_gain: m == -((e - delta) // 7)")
        need(
            direct == P_s * F(3) ** (7 * m - delta) * F(2) ** (-11 * m - d),
            "contact_gain: direct == P_s * F(3) ** (7 * m - delta) * F(2) ** (-11 * m - d)",
        )
    gain, (h, k2, recharged) = best_recharge(ancestor)
    need(
        run(recharged, "1" * k2 + "0" * h + wc * j + V) == end,
        "contact_gain: run(recharged, '1' * k2 + '0' * h + wc * j + V) == end",
    )
    continuation = continue_original(ancestor, 23 - e + r)
    out.append(
        {
            "ell": ell,
            "phase": c,
            "delta": delta,
            "d": d,
            "e": e,
            "j": j,
            "r": r,
            "period_steps": L,
            "period_odds": o,
            "ancestor_bits": ancestor.bit_length(),
            "ancestor_lt_n": ancestor < n,
            "contracting": direct < 1,
            "recharge_evens": h,
            "recharge_odds": k2,
            "recharge_gain": str(gain),
            "recharged_contracting": direct / gain < 1,
            "recharge_spends_beyond_contact": o * j + av + k2 > 7 * q + e + A,
            "original_continuation": continuation,
        }
    )
    if chosen is None and direct < 1:
        chosen = (ancestor, wc * j + V, B + U * q + H[:ell], direct, ell, c)
ancestor, V, source_word, ratio, ell, c = chosen
X = run(n, source_word)
Y = run(ancestor, V)
need(X == Y and ratio < 1, "contact_gain: X == Y and ratio < 1")
tail = ""
tail_rows = []
for h in range(1, 4097):
    tail += str(X % 2)
    X = step(X)
    Y = step(Y)
    need(X == Y, "contact_gain: X == Y")
    if h in (1, 65, 378, 1024, 2048, 4096):
        extended = scale(
            (source_word + tail).count("1"), len(source_word + tail)
        ) / scale((V + tail).count("1"), len(V + tail))
        need(extended == ratio, "contact_gain: extended == ratio")
        tail_rows.append(
            {"tail_steps": h, "equal_endpoint": True, "same_strict_ratio": True}
        )
summary = {
    "rows": len(out),
    "q": q,
    "e": e,
    "primitive_cofactor_bits": b.bit_length(),
    "contracting": sum((row["contracting"] for row in out)),
    "recharged_contracting": sum((row["recharged_contracting"] for row in out)),
    "newly_contracting": [
        row for row in out if row["recharged_contracting"] and (not row["contracting"])
    ],
    "profitable_beyond_contact": [
        row
        for row in out
        if row["recharge_spends_beyond_contact"] and row["recharge_gain"] != "1"
    ][:5],
    "profitable_actual_source_digit": [
        row
        for row in out
        if row["original_continuation"]["best_after_source_digit"] is not None
        and F(row["original_continuation"]["best_after_source_digit"]["gain"]) > 1
    ][:3],
    "two_odd_cycle_odd_remainder_examples": [
        row for row in out if row["period_odds"] == 2 and row["r"] == 1
    ][:3],
    "persistence_phase": c,
    "persistence_prefix": ell,
    "persistence": tail_rows,
    "seconds": round(monotonic() - started, 3),
}
(HERE / "contact_gain.json").write_text(
    json.dumps({"summary": summary, "rows": out}, indent=2) + "\n"
)
print(json.dumps(summary))

#!/usr/bin/env python3
"""Exact checks of each step in the proof of L13483 (occupancy floor).

No positive cycle of the shortcut map is known in the family the claim
concerns, so the run exercises the proof on the integer cycles of the maps
x -> (3x + q)/2 (x odd), x -> x/2 (x even) that have the same circuit
structure: k odd steps, then l or l+1 even steps, l = floor(k log2 3) - k.
Every primitive gap word with a positive cycle has exactly one such cycle
with elements prime to q, for one odd q. All arithmetic is exact integer
arithmetic.

Checks:

1. The circuit recurrence against the real map T (q = 1): for random k
   and gap words, the least positive integer a with the prescribed
   residue starts k odd steps and the prescribed gaps under T itself.
2. For every primitive gap word of length m with a positive cycle
   (k = 2..9, m = 3..13 in the full run), on its integer cycle:
   - the recurrence with q, and the circuit starts' distinctness;
   - Lemma 1: circuit starts followed by the same j gap letters agree
     modulo 2^M for the exact exponent M >= j lam, and, as the proof
     page remarks, modulo 2^(M + 1);
   - Lemma 2: at most as many a_i lie below 2^(j lam) as there are
     distinct cyclic factors of length j;
   - Lemma 3: both walk inequalities, the forward one with its q term;
   - the count of the proof in the form valid for every odd q: the
     backward and forward positions it names all lie below 2^(j lam),
     and their number is at most 2^j whenever 2^j < m.
3. Control, with content for k = 2, 3 only, where l = 1: some pair of
   circuit starts followed by the same j letters differs modulo
   2^(M + 2), so there the address check is sharp. For k >= 4 the next
   j letters fix a_i modulo 2^(M + l), l >= 2, and the control
   separates nothing.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py

Runtime: under 1 s with --quick (k = 2..5, m = 3..10), about 10 s full.
"""

import random
import sys
from math import gcd

from tools import Checker, evidence_parser

# gap-word lengths and run lengths of the exhaustive census
FULL_K = range(2, 10)
FULL_M = range(3, 14)
QUICK_K = range(2, 6)
QUICK_M = range(3, 11)
# levels j of the lemmas that the census checks
MAX_J = 6
# random windows of the recurrence check against T
WINDOWS = 4000
SEED = 13483


def params(k: int) -> tuple[int, int]:
    """Return (lam, l) for run length k: lam = floor(k log2 3), l = lam - k."""
    lam = (3**k).bit_length() - 1
    return lam, lam - k


def is_primitive(word: list[int]) -> bool:
    """Return whether no proper rotation of the word equals it."""
    m = len(word)
    return not any(
        (m % d == 0) and (word == word[d:] + word[:d]) for d in range(1, m)
    )


def cycle_points(k: int, word: list[int]) -> tuple[list[int], int] | None:
    """Return (a, q) for the integer cycle of the gap word, or None.

    The circuit starts are x_i = 2^k a_i - q on the map with the odd
    constant q. None is returned when the word has no positive cycle.
    """
    lam, l = params(k)
    m = len(word)
    betas = []
    total = 0
    for start in range(m):
        beta, exponent = 0, 0
        for i in range(m):
            gap = l + word[(start + i) % m]
            beta = 3**k * beta + ((1 << gap) - 1) * (1 << exponent)
            exponent += k + gap
        betas.append(beta)
        total = exponent
    delta = (1 << total) - 3 ** (k * m)
    if delta <= 0:
        return None
    common = delta
    for beta in betas:
        common = gcd(common, beta)
    return [beta // common for beta in betas], delta // common


def check_recurrence_against_map(checker: Checker, rng: random.Random) -> None:
    """Check that the recurrence's residue class follows the real map T."""
    bad = 0
    for _ in range(WINDOWS):
        k = rng.randint(2, 14)
        lam, l = params(k)
        j = rng.randint(1, 6)
        word = [rng.randint(0, 1) for _ in range(j)]
        # the constant C and exponent M of Lemma 1 for this window
        const, exponent = 0, 0
        for letter in word:
            gap = l + letter
            const = 3**k * const + ((1 << gap) - 1) * (1 << exponent)
            exponent += k + gap
        modulus = 1 << exponent
        a = (-const * pow(3 ** (k * j), -1, modulus)) % modulus
        # follow T itself from x = 2^k a - 1: k odd values, then exactly
        # l + letter even ones, for every circuit of the window
        x = (a << k) - 1
        ok = a % 2 == 1
        for letter in word:
            for _step in range(k):
                ok = ok and (x % 2 == 1)
                x = (3 * x + 1) // 2
            gap = l + letter
            ok = ok and (x % (1 << gap) == 0)
            x >>= gap
            ok = ok and (x % 2 == 1)
        bad += not ok
    checker.check(
        f"recurrence follows T on {WINDOWS} random windows",
        bad == 0,
        f"{bad} windows failed",
    )


def check_word(k: int, word: list[int], a: list[int], q: int) -> dict[str, bool]:
    """Return the outcome of every per-word check on one integer cycle."""
    lam, l = params(k)
    m = len(word)
    p3 = 3**k
    out = {
        "recurrence": True,
        "distinct": len(set(a)) == m,
        "address": True,
        "occupancy": True,
        "walk": True,
        "count": True,
        "sharp": False,
    }
    for i in range(m):
        nxt = a[(i + 1) % m]
        gap = l + word[i]
        # 2^(lam + zeta) a' = 3^k a + q (2^(l + zeta) - 1)
        out["recurrence"] &= (nxt << (k + gap)) == p3 * a[i] + q * ((1 << gap) - 1)
        # backward: 3^k a < 2^(lam + 1) a'; forward: a' < 2^eps a + q 2^(-k),
        # the latter multiplied through by 2^(lam + k)
        out["walk"] &= p3 * a[i] < (nxt << (lam + 1))
        out["walk"] &= (nxt << (lam + k)) < (p3 * a[i] << k) + (q << lam)
    for j in range(1, min(m, MAX_J) + 1):
        groups: dict[tuple[int, ...], list[int]] = {}
        for i in range(m):
            factor = tuple(word[(i + t) % m] for t in range(j))
            groups.setdefault(factor, []).append(a[i])
        for factor, members in groups.items():
            exponent = j * lam + sum(factor)
            # a_(i+j) is odd, so one bit beyond 2^M is fixed as well
            residues = {value % (1 << (exponent + 1)) for value in members}
            out["address"] &= len(residues) == 1
            # for l = 1 (k = 2, 3) two bits beyond 2^M are not fixed
            wider = {value % (1 << (exponent + 2)) for value in members}
            out["sharp"] |= len(wider) > 1
        below = sum(1 for value in a if value < (1 << (j * lam)))
        out["occupancy"] &= below <= len(groups)
        if (1 << j) < m:
            out["count"] &= count_holds(k, j, word, a, q)
    return out


def count_holds(k: int, j: int, word: list[int], a: list[int], q: int) -> bool:
    """Check the proof's count at level j on one integer cycle.

    With s = j lam - log2(a_min + 1): the positions i_0 - t for
    0 <= t <= s / (1 - eps) and i_0 + t for 1 <= t <= min(s / eps, 2^k / q)
    all carry a < 2^(j lam), and there are at most 2^j of them.
    """
    lam, _ = params(k)
    m = len(a)
    p3 = 3**k
    i0 = min(range(m), key=lambda i: a[i])
    top = 1 << (j * lam)
    base = a[i0] + 1
    if base > top:
        return True
    # t <= s / (1 - eps)  <=>  2^((lam + 1) t) (a_min + 1) <= 2^(j lam) 3^(k t)
    back = 0
    while (base << ((lam + 1) * (back + 1))) <= top * p3 ** (back + 1):
        back += 1
    # t <= s / eps  <=>  3^(k t) (a_min + 1) <= 2^(j lam + lam t)
    forward = 0
    while (forward + 1) * q <= (1 << k) and p3 ** (forward + 1) * base <= (
        top << (lam * (forward + 1))
    ):
        forward += 1
    positions = range(-back, forward + 1)
    inside = all(a[(i0 + t) % m] < top for t in positions)
    return inside and (len(positions) <= (1 << j))


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    checker = Checker()
    rng = random.Random(SEED)
    check_recurrence_against_map(checker, rng)
    ks, ms = (QUICK_K, QUICK_M) if args.quick else (FULL_K, FULL_M)
    totals = dict.fromkeys(
        ("recurrence", "distinct", "address", "occupancy", "walk", "count"), 0
    )
    words = sharp = unit = 0
    for k in ks:
        for m in ms:
            for code in range(1, (1 << m) - 1):
                word = [(code >> i) & 1 for i in range(m)]
                if not is_primitive(word):
                    continue
                points = cycle_points(k, word)
                if points is None:
                    continue
                a, q = points
                words += 1
                unit += q == 1
                outcome = check_word(k, word, a, q)
                sharp += outcome["sharp"]
                for name in totals:
                    totals[name] += not outcome[name]
    scope = f"k = {ks[0]}..{ks[-1]}, m = {ms[0]}..{ms[-1]}"
    checker.check(f"census is not empty ({words} words, {scope})", words > 0)
    labels = {
        "recurrence": "circuit recurrence with q",
        "distinct": "circuit starts are distinct",
        "address": "Lemma 1: next j letters fix a_i modulo 2^(M + 1)",
        "occupancy": "Lemma 2: occupancy below 2^(j lam)",
        "walk": "Lemma 3: backward and forward walk",
        "count": "the count: named positions lie below 2^(j lam), at most 2^j",
    }
    for name, label in labels.items():
        checker.check(
            f"{label}, on all {words} words",
            totals[name] == 0,
            f"{totals[name]} words failed",
        )
    checker.check(
        f"control: modulo 2^(M + 2) the address fails ({sharp} words separate)",
        sharp > 0,
    )
    print(f"  words whose cycle is a cycle of T itself (q = 1): {unit}")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())

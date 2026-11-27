"""Exact first test of installing the 103 guard by a joining ancestor.

This checks a source-preconditioning proposal, not an exit
supplier, an infinite ordinary orbit, or a proof of L528. Fractions are exact.
"""

import json
from collections import deque
from fractions import Fraction as F
from pathlib import Path

from tools import Checker

CHECKER = Checker(quiet=True)
OUTPUT = Path(__file__).resolve().parents[1] / "output"
END_CAP = F(16)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def step(x, multiplier=3, additive=1):
    return (multiplier * x + additive) // 2 if x & 1 else x // 2


def inverse_tree(root, peak, node_limit=500000):
    """All literal paths with EVERY inverse prefix price at most peak.

    Finiteness is proved in the accompanying attack text by finite vertices
    and the strictly increasing inverse price of every positive cycle. The
    node_limit is an operational guard; reaching it raises, never truncates.
    Paths having the same (value,length,weight) may be identified.
    """
    queue = deque([(root, 0, 0, "")])
    seen = {(root, 0, 0)}
    rows = []
    while queue:
        x, length, weight, word = queue.popleft()
        price = F(2**length, 3**weight)
        need(x <= price * root, "positive affine carry source-height bound")
        need(x + 1 <= price * (root + 1), "inverse source-height bound")
        need(price <= peak, "complete prefix ceiling")
        rows.append((x, length, weight, word, price))
        children = [(2*x, 0)]
        if x % 3 == 2:
            children.append(((2*x-1)//3, 1))
        for y, bit in children:
            next_price = price * F(2, 3**bit)
            if next_price > peak:
                continue
            key = (y, length+1, weight+bit)
            if key not in seen:
                seen.add(key)
                need(len(seen) < node_limit, "operational node limit reached")
                queue.append((*key, word+str(bit)))
    return rows


def literal_inverse(root, word):
    x = root
    for bit in word:
        if bit == "0":
            x *= 2
        else:
            need(x % 3 == 2, "literal odd inverse guard")
            x = (2*x-1)//3
            need(x & 1, "literal odd predecessor")
    return x


def prefix_stats(root, word):
    x, price, high = root, F(1), F(1)
    for bit in word:
        if bit == "0":
            x *= 2
            price *= 2
        else:
            need(x % 3 == 2, "prefix ternary guard")
            x = (2*x-1)//3
            price *= F(2, 3)
        high = max(high, price)
    return x, price, high


def closes_to_one(n):
    x = n
    for t in range(200000):
        if x == 1:
            return t
        x = step(x)
    raise ValueError("ordinary fixture did not reach one within test limit")


def capacity_test(peak):
    rows = inverse_tree(1, F(peak))
    max_odd = max(row[2] for row in rows)
    max_length = max(row[1] for row in rows)
    maximizer = next(row for row in rows if row[2] == max_odd)
    need(not any(x % 206 == 189 and price < END_CAP
                 for x, _, _, _, price in rows), "no cheap guarded ancestor of one")
    k = max_odd + 1
    n = 1 + 206*3**k
    # Replay every whole shadow path on one new ordinary root in the excluded
    # residue class, retaining the same exact price and endpoint phase.
    for x, length, weight, word, price in rows:
        lifted = literal_inverse(n, word)
        need(lifted == x + 206*2**length*3**(k-weight),
             "full original-source inverse congruence")
        need((lifted-x) % 103 == 0, "odd-prime phase inheritance")
        if word:
            need((lifted-x) % 2 == 0, "last inverse endpoint parity")
    return dict(peak=peak, states=len(rows), max_odd=max_odd,
                max_length=max_length, max_value=max(row[0] for row in rows),
                maximizer=dict(value=maximizer[0], word=maximizer[3],
                               price=str(maximizer[4])),
                excluded_precision=k, ordinary_root=str(n),
                root_converges_at=closes_to_one(n))


def acquired_test(n):
    rows = inverse_tree(n, F(32))
    candidates = [row for row in rows if row[0] >= 395
                  and row[0] % 206 == 189 and row[4] < END_CAP]
    if not candidates:
        return dict(root=n, states=len(rows), found=False,
                    scope="Complete peak-32 tree only; no unrestricted exclusion.")
    x, length, weight, word, price = min(candidates, key=lambda r: (r[1], r[4]))
    companion = -17 + 9*((x+17)//206)
    need(206*(companion+17) == 9*(x+17) and companion > 0,
         "literal positive A source")
    _, actual_price, high = prefix_stats(n, word)
    need(actual_price == price and high <= 32, "original source price")
    z = x
    p = F(1)
    max_original_k = F(z+1)
    for bit in reversed(word):
        need(z % 2 == int(bit), "forward replay of one original ancestor")
        p *= F(3**int(bit), 2)
        z = step(z)
        max_original_k = max(max_original_k, F(z+1)/p)
    need(z == n and p*price == 1, "one original root and exact clock")
    need(max_original_k == price*(n+1), "complete original ancestor cost")
    return dict(root=n, found=True, states=len(rows), ancestor=x,
                inverse_word=word, length=length, odd=weight,
                price=str(price), full_peak=str(high), companion=companion,
                conditional_leading_factor=str(F(9,206)*price),
                scope="Guard and initial price only; no cofinal payment or H2 transfer is inferred.")


def unbounded_peak_repair(s):
    """A variable-source repair, with final price in (12,16] and high peak.

    Symbols are in inverse order, E=0 and O=1. From root one,
    (EO)^(k-2) EEEOO ends at 3. An additional O^s has the desired
    103 phase precisely when s=89 mod 102; its literal ternary guard
    is installed in this NEW source, not in an already fixed one.
    """
    need(s % 102 == 89, "specified odd-prime phase")
    k = 2
    price = 2*F(4,3)**k*F(2,3)**s
    while price * F(4,3) <= END_CAP:
        k += 1
        price *= F(4,3)
    need(F(12) < price <= END_CAP, "fixed strict end-price margin")
    modulus = 3**s
    coefficient = 103*2**(2*k+1)
    phase = (-4 * pow(coefficient, -1, modulus)) % modulus
    if phase % 2:
        phase += modulus
    if (4 + coefficient*phase) % (3*modulus) == 0:
        phase += 2*modulus
    need(phase > 0 and phase % 2 == 0, "positive odd original root")
    n = 1 + 103*3**k*phase
    word = "01"*(k-2) + "00011" + "1"*s
    x, actual_price, high = prefix_stats(n, word)
    r = 3 + coefficient*phase
    need((r+1) % modulus == 0 and (r+1) % (3*modulus) != 0,
         "exact new-source ternary depth")
    need(x+1 == 2**s*((r+1)//modulus), "complete literal ancestor formula")
    need(x % 206 == 189 and x >= 395, "guarded positive phase")
    need(actual_price == price and high == 8*F(4,3)**(k-2),
         "both original end price and entire peak")
    m = -17 + 9*((x+17)//206)
    need(0 < m < n and F(m+1) < F(9,206)*price*(n+1),
         "strict original source cost at the initial companion")
    need(((m+1) & -(m+1)) == 8, "current companion depth three only")
    z = x
    for bit in reversed(word):
        need(z % 2 == int(bit), "forward literal whole repair word")
        z = step(z)
    need(z == n, "fixed root within one repair fixture")
    return dict(s=s, k=k, root=str(n), ancestor=str(x), companion=str(m),
                root_bits=n.bit_length(), inverse_word=word,
                phase_parameter=str(phase), final_price=str(price),
                full_peak=str(high), peak_numerator_bits=high.numerator.bit_length(),
                peak_denominator_bits=high.denominator.bit_length(),
                root_converges_at=closes_to_one(n), companion_converges_at=closes_to_one(m),
                scope="The original ordinary source varies; no fixed-source guard coverage or cofinal payment.")


def main():
    ratio = 2*pow(3, -1, 103) % 103
    need(ratio == 35 and pow(ratio, 102, 103) == 1
         and [s for s in range(1, 103) if pow(ratio, s, 103) == 99] == [89],
         "exact complete odd-prime phase period")
    capacities = [capacity_test(h) for h in (4, 8, 16, 32, 64, 128, 256)]
    acquired = [acquired_test(n) for n in (7, 11, 19, 25, 31, 47, 79, 101,
                                           334, 451, 767, 760)]
    repairs = [unbounded_peak_repair(s) for s in (89, 191, 293, 395)]
    untuned = []
    for k in (4, 11, 18, 132, 276, 420, 563):
        n = 1 + 206*3**k
        word = "01"*(k-2) + "00011"
        r = literal_inverse(n, word)
        need(r == 3 + 206*2**(2*k+1) and r % 3 == 1,
             "untuned same-source tail fails before its first odd inverse")
        untuned.append(dict(k=k, root=str(n), terminal_residue_mod3=r%3,
                            next_odd_inverse_legal=False))
    # Same-source cycle controls: inverse price grows for both +1 maps, while
    # the signed fixed point makes an infinite bounded-price inverse path.
    need(step(1, 3, -1) == 1, "signed positive fixed point")
    ternary_cycle_price = F(4, 3)
    quinary_cycle_price = F(32, 25)
    signed_cycle_price = F(2, 3)
    controls = dict(ternary_positive_cycle=str(ternary_cycle_price),
                    quinary_positive_cycle=str(quinary_cycle_price),
                    signed_fixed_point=str(signed_cycle_price))
    need(ternary_cycle_price > 1 and quinary_cycle_price > 1
         and signed_cycle_price < 1, "cycle-price controls")
    for multiplier, cycle in ((3, [1, 2, 1]), (5, [1, 3, 8, 4, 2, 1])):
        need(all(step(a, multiplier) == b for a,b in zip(cycle, cycle[1:])),
             "literal positive cousin cycle")
    result = dict(capacities=capacities, acquired=acquired, repairs=repairs,
                  untuned=untuned, controls=controls,
                  scope="No fixed positive divergent source, cofinal output payment, or exit supplier.")
    (OUTPUT / "guard_ancestor_checks.json").write_text(json.dumps(result, indent=2)+"\n")
    for row in capacities:
        print(json.dumps({k: row[k] for k in
                         ("peak", "states", "max_odd", "max_length", "excluded_precision", "root_converges_at")}))
    for row in acquired:
        print(json.dumps(row))
    for row in repairs:
        print(json.dumps({k: row[k] for k in ("s", "k", "root_bits",
                         "peak_numerator_bits", "peak_denominator_bits",
                         "root_converges_at", "companion_converges_at")}))
    print(json.dumps(controls))


if __name__ == "__main__":
    main()

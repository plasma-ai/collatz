"""Exact first tests for the two-branch arithmetic attack.

No infinite exclusion is inferred from the finite checks.  Run under the
repository environment, with ordinary Python (no third-party modules).
"""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(t, letter):
    if letter == "A":
        require(t % 2 == 0, "A admission")
        return 3 * t // 2
    require(t % 8 == 7, "B admission")
    return (9 * t + 1) // 8


def affine(word):
    p, q, c = 1, 1, 0
    for letter in word:
        if letter == "A":
            p, q, c = 3 * p, 2 * q, 3 * c
        else:
            p, q, c = 9 * p, 8 * q, 9 * c + q
    return p, q, c


def least(word):
    p, q, c = affine(word)
    r = (-c * pow(p, -1, q)) % q
    return r or q


def orbit(t, word):
    values = [t]
    for letter in word:
        t = step(t, letter)
        values.append(t)
    return values


def finite_dictionary():
    count = 0
    zeta_tests = 0
    for n in range(1, 11):
        for letters in product("AB", repeat=n):
            word = "".join(letters)
            p, q, c = affine(word)
            r = least(word)
            values = orbit(r, word)
            require(0 <= c < p, "normalized affine tail outside [0,1)")
            require(q * values[-1] == p * r + c, "affine endpoint")
            require(values[-1] > r, "positive growth")
            native = 4 * r - 1
            coefficient_num, coefficient_den = 1, 1
            for block_index, letter in enumerate(word):
                for bit in ("1" if letter == "A" else "110"):
                    require(native % 2 == int(bit), "literal native parity")
                    if bit == "1":
                        native = (3 * native + 1) // 2
                        coefficient_num *= 3
                    else:
                        native //= 2
                    coefficient_den *= 2
                    require(coefficient_num >= coefficient_den, "native prefix liveness")
                require(native + 1 == 4 * values[block_index + 1], "native boundary")
            tau = F(values[-1] * q, p)
            lam = F(1)
            for i, letter in enumerate(word):
                delta = tau * lam - values[i]
                require(0 <= delta < 1, "finite floor representation")
                require(delta < F(2, 3) if letter == "A" else delta >= F(1, 9),
                        "fractional admission")
                lam *= F(3, 2) if letter == "A" else F(9, 8)
                zeta_tests += 1
            # The genuine incoming images have disjoint ternary suffixes.
            last, before, after = word[-1], values[-2], values[-1]
            inverse = 2 * after // 3 if last == "A" else (8 * after - 1) // 9
            require(inverse == before, "ternary/binary suffix decoder")
            require(after % 3 == 0 if last == "A" else after % 9 == 8,
                    "inverse admission")
            count += 1
    return {"nonempty_words_through_10": count, "floor_checks": zeta_tests}


def finite_modulus_cycles():
    """Exact positive representatives can mimic either fixed control.

    These are real admitted edges, not only formal quotient edges.  Their
    finite lifting lengths increase with the source: they are not fixed-source
    counterexamples to avoidance.
    """
    records = []
    for modulus in (8, 16, 64, 72, 432, 1000):
        # One complete MHI branch preserves the residue of a fixed point.
        a = 2 * modulus
        b = 8 * modulus - 1
        require(step(a, "A") % modulus == a % modulus == 0, "A quotient loop")
        require(step(b, "B") % modulus == b % modulus == modulus - 1,
                "B quotient loop")
        records.append({"modulus": modulus, "A_edge": [a, step(a, "A")],
                        "B_edge": [b, step(b, "B")]})
    # At any prescribed length the B-loop lifts to a positive literal path.
    lifts = []
    for n in (1, 2, 4, 8, 16, 32):
        t = 8**n - 1
        values = orbit(t, "B" * n)
        require(values[-1] == 9**n - 1, "B lift endpoint")
        lifts.append({"length": n, "source": t, "endpoint": values[-1]})
    return {"residue_loops": records, "moving_source_lifts": lifts}


def rational_base_control():
    """J=ceil(3t/2) gives an infinite native integer path in the AFS tree.

    Termination of MD division and admissibility of appended digits are
    checked separately.  Infinite existence is proved by J(t)>t for t>0;
    the 128 steps here test the exact representation interface only.
    """
    def digits(t):
        out = []
        while t:
            t, digit = divmod(2 * t, 3)
            out.append(str(digit))
        return "".join(reversed(out))

    t = 1
    first = [t]
    for i in range(128):
        digit = t % 2
        nxt = (3 * t + digit) // 2
        require(nxt > t, "positive infinite control")
        require(digits(nxt) == digits(t) + str(digit), "AFS append interface")
        t = nxt
        if i < 11:
            first.append(t)
    return {"initial_values": first, "exact_append_checks": 128}


def swap_and_pumping_tests():
    # An adjacent AB -> BA swap has carry increment 1 before contextual scales.
    pa, qa, ca = affine("AB")
    pb, qb, cb = affine("BA")
    require((pa, qa, ca) == (27, 16, 2), "AB composition")
    require((pb, qb, cb) == (27, 16, 3), "BA composition")
    require((least("AB"), least("BA")) == (10, 7), "least source swap")
    # A later adjacent swap changes ordinary carry monotonically, but its
    # paid representative can move in either direction due to the modulus.
    up = down = None
    checked = 0
    for length in range(2, 9):
        for letters in product("AB", repeat=length):
            word = "".join(letters)
            for i in range(length - 1):
                if word[i:i+2] != "AB":
                    continue
                swapped = word[:i] + "BA" + word[i+2:]
                p, q, c = affine(word)
                ps, qs, cs = affine(swapped)
                _, qprefix, _ = affine(word[:i])
                psuffix, _, _ = affine(word[i+2:])
                require((p, q) == (ps, qs), "same total multiplier")
                require(cs - c == qprefix * psuffix, "contextual commutator")
                r, rs = least(word), least(swapped)
                record = {"word": word, "swapped": swapped, "r": r,
                          "swapped_r": rs, "carry": c, "swapped_carry": cs}
                if rs > r and up is None:
                    up = record
                if rs < r and down is None:
                    down = record
                checked += 1
    require(up is not None and down is not None, "both representative directions")
    # Pure periodic future has fixed point -c/(p-q), in [-1,0].  Verify
    # on finite mixed words; the analytic inequalities prove this for all.
    fixed_checked = 0
    for length in range(1, 10):
        for letters in product("AB", repeat=length):
            word = "".join(letters)
            p, q, c = affine(word)
            fixed = -F(c, p-q)
            require(-1 <= fixed <= 0, "periodic center interval")
            if "A" in word and "B" in word:
                require(-1 < fixed < 0, "mixed periodic center")
            fixed_checked += 1
    return {"swaps_checked": checked, "admission_increase": up,
            "admission_decrease": down, "periodic_centers_checked": fixed_checked}


def compact_surrogate_and_run_charge():
    """Test two attempted repairs without forgetting original admission."""
    def valuation(p, t):
        exponent = 0
        while t % p == 0:
            t //= p
            exponent += 1
        return exponent

    compact = []
    for k in (1, 2, 4, 8, 16, 32, 64):
        word = "A" * k + "B"
        p, q, c = affine(word)
        r = least(word)
        orbit(r, word)
        delta = F(c, p)
        product_value = delta / (2**valuation(2, r) * 3**valuation(3, r))
        require(product_value <= F(1, 9 * 3**k), "compact product upper bound")
        compact.append({"A_length": k, "source": r,
                        "delta": str(delta), "compact_product": str(product_value)})

    run_words = 0
    for a in range(33):
        for b in range(33):
            if a + b == 0:
                continue
            for word in ("A" * a + "B" * b, "B" * b + "A" * a):
                end = orbit(least(word), word)[-1]
                require(end + 1 >= max(3**a, 9**b), "one-switch endpoint toll")
                # Cubing removes the irrational exponent 3^(2N/3).
                require((end + 1)**3 >= 3**(2 * (a+b)), "one-switch exponential toll")
                require(5**(a+b) * (end+1) >= 8**(a+b), "one-switch 8/5 price")
                run_words += 1
    # Applying the one-switch exponent to an arbitrary switched chain is false.
    t = 1148
    word = ""
    for _ in range(17):
        letter = "A" if t % 2 == 0 else "B"
        t = step(t, letter)
        word += letter
    require(t == 201324, "strong-run-price witness endpoint")
    require((t + 1)**3 < 3**34, "strong all-chain extension must fail")
    require(5**17 * 4 * t >= 8**17, "witness does not refute MHI rank price")
    native = 4591
    numerator, denominator, native_steps = 1, 1, 0
    for letter in word:
        for bit in ("1" if letter == "A" else "110"):
            require(native % 2 == int(bit), "run-price native parity")
            if bit == "1":
                native = (3 * native + 1) // 2
                numerator *= 3
            else:
                native //= 2
            denominator *= 2
            native_steps += 1
            require(numerator >= denominator, "run-price native liveness")
    require((native_steps, native) == (29, 805295), "run-price native endpoint")
    return {"compact_products": compact, "one_switch_words_checked": run_words,
            "all_chain_strong_price_failure": {"source": 1148, "word": word,
              "endpoint": t, "endpoint_plus_one_cubed": (t+1)**3,
              "comparison_3_power_34": 3**34}}


def finite_language_counts():
    rows = []
    for n in range(1, 6):
        modulus = 8**n
        count = 0
        for residue in range(modulus):
            outputs = []
            for t in (residue, residue + modulus):
                accepted = True
                for _ in range(n):
                    if t % 2 == 0:
                        t = 3 * t // 2
                    elif t % 8 == 7:
                        t = (9 * t + 1) // 8
                    else:
                        accepted = False
                        break
                outputs.append(accepted)
            require(outputs[0] == outputs[1], "positive native lift of cylinder")
            count += outputs[0]
        require(count == 5**n, "finite cylinder mass")
        rows.append({"N": n, "modulus": modulus, "accepted_classes": count})
    return rows


result = {"dictionary": finite_dictionary(),
          "finite_modulus": finite_modulus_cycles(),
          "rational_base": rational_base_control(),
          "swaps_and_pumping": swap_and_pumping_tests(),
          "repairs": compact_surrogate_and_run_charge(),
          "finite_language_counts": finite_language_counts()}
output = (Path(__file__).resolve().parents[1] / "output" / "two_branch.json")
output.write_text(json.dumps(result, indent=2) + "\n")

#!/usr/bin/env python3
"""Independent exact reproduction legs for the surviving parts of L600.

This route is structurally different from the author's brute-force tables:

* a parity word is sent backward to its cylinder residue by the closed carry
  formula, rather than found by scanning seed residues;
* q is recovered one binary digit at a time by Hensel lifting through
  f(q) = (9**q - 1)/8, rather than found by scanning q;
* forward shortcut-T iteration is used only as an independent final check.

The boundary leg explicitly includes 2**N-1, 2**N-3, and 2**N-5.  A concrete
failing input is also exercised: a flipped parity letter must be rejected by
the residue check.
"""

from __future__ import annotations

import argparse


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(x: int, length: int) -> tuple[int, ...]:
    letters: list[int] = []
    for _ in range(length):
        letters.append(x & 1)
        x = shortcut_t(x)
    return tuple(letters)


def cylinder_residue(word: tuple[int, ...]) -> int:
    """Return -C_N*3^(-O_N) mod 2^N directly from the word."""
    carry = 0
    odd_count = 0
    for k, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + (bit << k)
        odd_count += bit
    modulus = 1 << len(word)
    return (-carry * pow(pow(3, odd_count, modulus), -1, modulus)) % modulus


def f_mod(q: int, bits: int) -> int:
    """Compute ((9**q-1)/8) mod 2**bits without constructing 9**q."""
    lifted_modulus = 1 << (bits + 3)
    numerator_residue = (pow(9, q, lifted_modulus) - 1) % lifted_modulus
    assert numerator_residue % 8 == 0
    return numerator_residue // 8


def hensel_q(target: int, bits: int) -> int:
    """Recover the unique q mod 2**bits with f(q)=target mod 2**bits."""
    q = 0
    for bit_index in range(bits):
        width = bit_index + 1
        modulus = 1 << width
        candidates = (q, q + (1 << bit_index))
        matches = [c for c in candidates if f_mod(c, width) == target % modulus]
        assert len(matches) == 1, (bit_index, q, target, matches)
        q = matches[0]
    return q


def reproduce_theorem_1(max_h: int) -> int:
    checked = 0
    for h in range(1, max_h + 1):
        modulus = 1 << h
        for word_code in range(1, modulus, 2):
            word = tuple((word_code >> k) & 1 for k in range(h))
            residue = cylinder_residue(word)
            assert residue & 1
            assert parity_word(residue, h) == word

            q = hensel_q(residue, h)
            assert 1 <= q < modulus and q & 1
            assert f_mod(q, h) == residue

            n = (1 << (2 * q)) - 1
            y = (pow(9, q) - 1) // 8
            x = n
            for _ in range(2 * q + 3):
                x = shortcut_t(x)
            assert x == y
            assert parity_word(y, h) == word
            assert n.bit_length() == 2 * q
            checked += 1
        print(f"THEOREM1 h={h}: {modulus // 2} odd-start words checked")
    return checked


def check_boundary_family(max_n: int) -> int:
    exponents = [n for n in (16, 32, 64) if n <= max_n]
    checked = 0
    for exponent in exponents:
        horizon = exponent + 8
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            word = parity_word(seed, horizon)
            residues = [cylinder_residue(word[:h]) for h in range(1, horizon + 1)]
            for h, residue in enumerate(residues, start=1):
                assert residue == seed % (1 << h), (exponent, delta, h)
                if h < horizon:
                    eta = (residues[h] - residue) >> h
                    assert eta in (0, 1)
                    assert eta == ((seed >> h) & 1)
            checked += 1
            print(
                f"BOUNDARY N={exponent} seed=2^N-{delta}: "
                f"{horizon} cylinder prefixes and eta bits checked"
            )

    # Named failing input: flip the first parity letter while keeping the seed.
    seed = (1 << 16) - 3
    true_word = parity_word(seed, 24)
    bad_word = (1 - true_word[0],) + true_word[1:]
    rejected = cylinder_residue(bad_word) != seed % (1 << len(bad_word))
    assert rejected
    print("NEGATIVE CONTROL: flipped first parity letter rejected")
    return checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-h", type=int, required=True)
    parser.add_argument("--boundary-max-n", type=int, required=True)
    args = parser.parse_args()
    assert 1 <= args.max_h <= 12
    assert 16 <= args.boundary_max_n <= 128

    theorem_count = reproduce_theorem_1(args.max_h)
    boundary_count = check_boundary_family(args.boundary_max_n)
    print(
        "L600 INDEPENDENT REPRODUCTION PASS: "
        f"theorem1_words={theorem_count}, boundary_seeds={boundary_count}"
    )


if __name__ == "__main__":
    main()

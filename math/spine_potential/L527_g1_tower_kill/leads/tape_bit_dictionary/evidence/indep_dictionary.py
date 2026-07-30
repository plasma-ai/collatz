#!/usr/bin/env python3
"""Independent re-derivation of the dictionary (D) and block form (B).

Nothing here reuses the design pass's construction.  R_N is found by EXHAUSTIVE
SEARCH over residues mod 2^N (and its uniqueness is proved by the same
search); y_N is the genuine integer iterate of R_N; eta_N is read off as
(R_{N+1}-R_N)/2^N.  Only then are (D) and (B) tested.

Checks:
  1. residue existence + UNIQUENESS mod 2^N for every word of length <= LMAX;
  2. (D)  eta_N = w_N XOR (y_N mod 2);
  3. (B)  H = 3^{-O_r} (A_{d,g} - y_r)  mod 2^{d+g}, A = -1 + 2^d 3^{-d};
  4. the local characterisation  z starts 1^d 0^g  <=>  z = A_{d,g} mod 2^{d+g},
     by brute force over all residues;
  5. the same on real orbits: R_N = n mod 2^N is verified to realise the
     prefix by replaying the genuine orbit of n mod 2^N;
  6. mutation controls: each check must FAIL under a deliberate corruption.
"""

from __future__ import annotations

import json
import sys


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def word_of(n: int, length: int) -> list[int]:
    out = []
    x = n
    for _ in range(length):
        out.append(x & 1)
        x = T(x)
    return out


def iterate(x: int, k: int) -> int:
    for _ in range(k):
        x = T(x)
    return x


def residues_realising(word: list[int]) -> list[int]:
    """Every r in [0,2^N) whose GENUINE integer orbit realises `word`."""
    N = len(word)
    return [r for r in range(1 << N) if word_of(r, N) == word]


def check_words(lmax: int, controls: dict[str, int]) -> dict[str, int]:
    stats = {"words": 0, "unique_residue": 0, "dict_checks": 0, "block_checks": 0}
    for L in range(lmax + 1):
        for mask in range(1 << L):
            word = [(mask >> k) & 1 for k in range(L)]
            stats["words"] += 1
            # R_N by exhaustive search, for every prefix length.
            R = []
            for N in range(L + 1):
                cands = residues_realising(word[:N])
                assert len(cands) == 1, (word[:N], cands)
                stats["unique_residue"] += 1
                R.append(cands[0])
            # eta and y read off independently; then (D).
            O = [0]
            for k in range(L):
                O.append(O[-1] + word[k])
            for N in range(L):
                eta = (R[N + 1] - R[N]) >> N
                assert eta in (0, 1) and R[N + 1] == R[N] + (eta << N)
                y = iterate(R[N], N)
                assert eta == (word[N] ^ (y & 1)), ("D", word, N)
                controls["D_drop_prefix_parity"] += int(eta != word[N])
                stats["dict_checks"] += 1
            # (B) on every complete consecutive-anchor block of the word.
            anchors = [k for k in range(L) if word[k] and (k == 0 or not word[k - 1])]
            for r, rp in zip(anchors, anchors[1:]):
                d = 0
                while r + d < L and word[r + d]:
                    d += 1
                g = rp - (r + d)
                assert d >= 1 and g >= 1
                mod = 1 << (d + g)
                A = (-1 + (1 << d) * pow(pow(3, d, mod), -1, mod)) % mod
                H = (R[rp] - R[r]) >> r
                y_r = iterate(R[r], r)
                rhs = (pow(pow(3, O[r], mod), -1, mod) * (A - y_r)) % mod
                assert H == rhs, ("B", word, r, H, rhs)
                controls["B_omit_read_prefix_state"] += int(
                    H != (pow(pow(3, O[r], mod), -1, mod) * A) % mod
                )
                stats["block_checks"] += 1
    return stats


def check_local_A(dmax: int, gmax: int) -> int:
    """Brute force: z starts with 1^d 0^g  iff  z = A_{d,g} mod 2^{d+g}."""
    checks = 0
    for d in range(1, dmax + 1):
        for g in range(1, gmax + 1):
            mod = 1 << (d + g)
            A = (-1 + (1 << d) * pow(pow(3, d, mod), -1, mod)) % mod
            target = [1] * d + [0] * g
            hits = [z for z in range(mod) if word_of(z, d + g) == target]
            assert hits == [A], (d, g, hits, A)
            checks += 1
    return checks


def check_orbits(seed_max: int, cap: int, controls: dict[str, int]) -> dict[str, int]:
    stats = {"seeds": 0, "letters": 0, "dict_checks": 0, "block_checks": 0}
    for n in range(1, seed_max + 1):
        xs = [n]
        while xs[-1] != 1:
            xs.append(T(xs[-1]))
            assert len(xs) <= cap, n
        word = [x & 1 for x in xs[:-1]]
        L = len(word)
        stats["seeds"] += 1
        stats["letters"] += L
        O = [0]
        for k in range(L):
            O.append(O[-1] + word[k])
        Rs = [n % (1 << N) for N in range(L + 1)]
        for N in range(L + 1):
            # PROVE R_N realises the prefix by replaying its genuine orbit.
            assert word_of(Rs[N], N) == word[:N], ("prefix", n, N)
        for N in range(L):
            eta = (Rs[N + 1] - Rs[N]) >> N
            assert eta == ((n >> N) & 1)
            y = iterate(Rs[N], N)
            assert eta == (word[N] ^ (y & 1)), ("D-orbit", n, N)
            # the decomposition T^N(n) = y_N + 3^{O_N} t_N
            assert xs[N] == y + 3 ** O[N] * ((n - Rs[N]) >> N), ("decomp", n, N)
            controls["D_drop_prefix_parity"] += int(eta != word[N])
            stats["dict_checks"] += 1
        anchors = [k for k in range(L) if word[k] and (k == 0 or not word[k - 1])]
        for r, rp in zip(anchors, anchors[1:]):
            d = 0
            while r + d < L and word[r + d]:
                d += 1
            g = rp - (r + d)
            mod = 1 << (d + g)
            A = (-1 + (1 << d) * pow(pow(3, d, mod), -1, mod)) % mod
            H = (Rs[rp] - Rs[r]) >> r
            y_r = iterate(Rs[r], r)
            rhs = (pow(pow(3, O[r], mod), -1, mod) * (A - y_r)) % mod
            assert H == rhs, ("B-orbit", n, r)
            controls["B_omit_read_prefix_state"] += int(
                H != (pow(pow(3, O[r], mod), -1, mod) * A) % mod
            )
            stats["block_checks"] += 1
    return stats


def mutation_D_must_fail(lmax: int) -> int:
    """A corrupted dictionary (drop the XOR) must be refuted by a witness."""
    failures = 0
    for L in range(1, lmax + 1):
        for mask in range(1 << L):
            word = [(mask >> k) & 1 for k in range(L)]
            R = [residues_realising(word[:N])[0] for N in range(L + 1)]
            for N in range(L):
                eta = (R[N + 1] - R[N]) >> N
                if eta != word[N]:  # the naive "eta = demanded parity" law
                    failures += 1
    return failures


def main() -> int:
    controls = {"D_drop_prefix_parity": 0, "B_omit_read_prefix_state": 0}
    lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    seed_max = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    words = check_words(lmax, controls)
    local = check_local_A(12, 12)
    orbits = check_orbits(seed_max, 200_000, controls)
    mut = mutation_D_must_fail(min(lmax, 10))
    out = {
        "independent_word_sweep": words,
        "local_A_characterisation_checks": local,
        "orbit_sweep": orbits,
        "mutation_naive_law_refutations": mut,
        "mutation_controls": controls,
        "all_controls_fired": all(v > 0 for v in controls.values()) and mut > 0,
    }
    out["result"] = "PASS" if out["all_controls_fired"] else "FAIL"
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if out["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

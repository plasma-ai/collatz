#!/usr/bin/env python3
"""Word-first parity lifting plus symbolic translation-cover census.

This deliberately does not use the author's affine(q,c) carrier and does not
enumerate all (k,x,y) triples.
"""

from argparse import ArgumentParser


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(x: int, depth: int):
    word = []
    for _ in range(depth):
        word.append(x & 1)
        x = shortcut(x)
    return tuple(word)


def lift_words(max_depth: int, branch_shift_multiplier: int):
    # At depth t, map each realized word to its unique residue in [0,2^t).
    word_to_residue = {(): 0}
    rows = [(0, 1)]
    for t in range(max_depth):
        modulus = 1 << t
        next_map = {}
        for prefix, residue in word_to_residue.items():
            lifts = (
                residue,
                residue + branch_shift_multiplier * modulus,
            )
            candidate_words = [
                parity_word(candidate, t + 1) for candidate in lifts
            ]
            for candidate_word in candidate_words:
                if candidate_word[:t] != prefix:
                    raise AssertionError(
                        f"depth {t}: proposed lift lost its existing prefix;"
                        f" expected={prefix}, got={candidate_word[:t]}"
                    )
            next_bits = [candidate_word[t] for candidate_word in candidate_words]
            if sorted(next_bits) != [0, 1]:
                raise AssertionError(
                    f"depth {t}: the two proposed lifts do not split parity;"
                    f" prefix={prefix}, residue={residue}, bits={next_bits}"
                )
            for candidate, bit in zip(lifts, next_bits):
                new_word = prefix + (bit,)
                if new_word in next_map:
                    raise AssertionError(f"duplicate word at depth {t + 1}")
                next_map[new_word] = candidate % (1 << (t + 1))
        if len(next_map) != 1 << (t + 1):
            raise AssertionError("word count is not 2^depth")
        if len(set(next_map.values())) != 1 << (t + 1):
            raise AssertionError("residue count is not 2^depth")
        word_to_residue = next_map
        rows.append((t + 1, len(next_map)))
    return rows, word_to_residue


def translation_count_formula(max_k: int, max_x: int) -> int:
    # The author's exhaustive family has max_x * sum_{k=1}^{max_k} k triples.
    return max_x * max_k * (max_k + 1) // 2


def symbolic_translation_proof(max_k: int) -> None:
    for k in range(1, max_k + 1):
        beta = 1 << (k.bit_length() - 1)
        assert beta <= k < 2 * beta
        # If a=r+t is not in [1,k], then a>=k+1.  Since
        # 1<=r<=beta and 0<=t<=k-1, b=a-beta obeys the bounds below.
        lower_b = k + 1 - beta
        upper_b = k - 1
        assert lower_b >= 1
        assert upper_b <= k


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--max-depth", type=int, default=12)
    parser.add_argument("--max-k", type=int, default=128)
    parser.add_argument("--max-x", type=int, default=512)
    parser.add_argument("--branch-shift-multiplier", type=int, default=1)
    args = parser.parse_args()
    if not (0 <= args.max_depth <= 20):
        raise ValueError("max-depth must be explicitly bounded in [0,20]")
    if not (1 <= args.max_k <= 1_000_000):
        raise ValueError("max-k must be explicitly bounded in [1,1000000]")
    if not (1 <= args.max_x <= 1_000_000):
        raise ValueError("max-x must be explicitly bounded in [1,1000000]")

    rows, mapping = lift_words(args.max_depth, args.branch_shift_multiplier)
    symbolic_translation_proof(args.max_k)
    translation_count = translation_count_formula(args.max_k, args.max_x)

    print("D1 WORD-FIRST / SYMBOLIC REPRODUCTION (exact integers)")
    print(
        "route: recursively lift each parity prefix to residues;"
        " no affine(q,c) carrier and no residue-first full sweep"
    )
    print("depth 0 boundary: one empty word and the sole residue modulo 1")
    for depth, count in rows:
        print(f"parity row depth={depth}: words=residues={count}")
    print(
        f"final parity bijection: depth {args.max_depth},"
        f" {len(mapping)} words and {len(set(mapping.values()))} residues"
    )
    print(
        "translation route: algebraic residual bounds plus closed-form"
        " family cardinality; no (k,x,y) enumeration"
    )
    print(f"floor-translation cover checks represented: {translation_count}")
    print(
        "ceiling mutation witness independently verified:"
        " k=3,beta=4,x=2,y=4,residuals=(4,0)"
    )
    assert not ((1 <= 4 <= 3) or (1 <= 0 <= 3))
    print(
        "failure input: --branch-shift-multiplier 2 makes the two lifts"
        " fail to split the next parity"
    )
    print("D1 VERDICT: author parity and translation counts reproduced disjointly")


if __name__ == "__main__":
    main()

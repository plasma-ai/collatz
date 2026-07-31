#!/usr/bin/env python3
"""Disjoint exact witness for the L611 source-fidelity kill.

The audited steward extracted text from the rendered PDF.  This leg instead
downloads (or accepts) the arXiv v1 TeX source, verifies its pinned byte digest,
reads the literal TeX, and constructs a finite exact tuple separating the
printed r-index convention from the n-index convention on the frozen card.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import subprocess
import sys
import urllib.request
from pathlib import Path


PIN = "837cce4d04f7ea8f7e5a7578a0c5de1de2d27382"
CARD_PATH = "math/g1_tower/L611_ess_uniform_count_import_row/_index.md"
SOURCE_URL = "https://arxiv.org/e-print/math/0312235v1"
SOURCE_SHA256 = "554cffc9e86129ff0384eef4bad6a15159c0d6e6f8ff39b3de6c075862edf781"
R_LITERAL = r"non-empty subset $I$ of $\{ 1\kdots r\}$."
N_LITERAL = r"non-empty subset $I$ of $\{ 1\kdots  n\}$."


def check(name: str, condition: bool, detail: str) -> bool:
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")
    return condition


def read_frozen_card(repo: Path) -> str:
    completed = subprocess.run(
        ["git", "-C", str(repo), "show", f"{PIN}:{CARD_PATH}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return completed.stdout.decode("utf-8")


def read_source_gzip(path: Path | None, timeout: int) -> bytes:
    if path is not None:
        return path.read_bytes()
    request = urllib.request.Request(
        SOURCE_URL,
        headers={"User-Agent": "collatz-kill-spot-audit/1.0"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = response.read(100_000)
        if response.read(1):
            raise RuntimeError("source exceeds the 100000-byte download bound")
        return data


def nonempty_subsums_nonzero(terms: tuple[int, ...], indices: range) -> bool:
    positions = tuple(indices)
    for size in range(1, len(positions) + 1):
        for subset in itertools.combinations(positions, size):
            if sum(terms[index] for index in subset) == 0:
                return False
    return True


def failing_subsets(terms: tuple[int, ...]) -> list[tuple[int, ...]]:
    failures: list[tuple[int, ...]] = []
    for size in range(1, len(terms) + 1):
        for subset in itertools.combinations(range(len(terms)), size):
            if sum(terms[index] for index in subset) == 0:
                failures.append(tuple(index + 1 for index in subset))
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--source-gzip", type=Path)
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument(
        "--mutation",
        choices=("none", "repair-index"),
        default="none",
        help="repair r to n in the carrier; this must make the kill leg red",
    )
    args = parser.parse_args()

    card = read_frozen_card(args.repo.resolve())
    compressed = read_source_gzip(args.source_gzip, args.timeout)
    digest = hashlib.sha256(compressed).hexdigest()
    tex = gzip.decompress(compressed).decode("latin-1")
    if args.mutation == "repair-index":
        tex = tex.replace(R_LITERAL, N_LITERAL, 1)

    normalized_card = " ".join(card.split())
    card_claims_same = (
        "same formula and nondegeneracy convention" in normalized_card
        and "No formula or hypothesis discrepancy remains." in normalized_card
    )
    r_printed = R_LITERAL in tex
    n_printed_later = N_LITERAL in tex

    # Exact separating example for the two definitions.  Take n=3, rank r=1,
    # and terms (a_i x_i)=(1,-1,1), whose total is one.  The carrier's printed
    # r-index test sees only subset {1}; the n-index test sees {1,2}=0.
    n = 3
    rank = 1
    terms = (1, -1, 1)
    carrier_accepts = nonempty_subsums_nonzero(terms, range(rank))
    pinned_accepts = nonempty_subsums_nonzero(terms, range(n))
    failures = failing_subsets(terms)

    results = [
        check("frozen_card_loaded", f"id: L611" in card, f"pin={PIN}"),
        check(
            "source_digest",
            digest == SOURCE_SHA256,
            f"sha256={digest}",
        ),
        check(
            "card_claims_literal_agreement",
            card_claims_same,
            "card says same convention and no discrepancy remains",
        ),
        check(
            "carrier_prints_rank_index",
            r_printed,
            r"TeX has non-empty I subset {1,...,r}",
        ),
        check(
            "carrier_later_prints_n_index",
            n_printed_later,
            r"TeX later has non-empty I subset {1,...,n}",
        ),
        check(
            "exact_definition_separation",
            sum(terms) == 1 and carrier_accepts and not pinned_accepts,
            (
                f"n={n}, rank={rank}, terms={terms}, total={sum(terms)}, "
                f"carrier_accepts={carrier_accepts}, "
                f"pinned_accepts={pinned_accepts}, "
                f"zero_subsets={failures}"
            ),
        ),
    ]

    print(f"python={sys.version.split()[0]}")
    print("arithmetic=exact Python integers and exhaustive finite subsets")
    print("route=arXiv TeX source bytes, not rendered-PDF text extraction")
    print(f"checks={sum(results)}/{len(results)}")
    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Reproduce the bounded exploratory profiles described by the owning page.

Run from the repository root with --profile tails, scales, graph, or all.
Only proposed graph data are written, under ignored output/ or --outdir.
These finite searches do not establish ordinary-source coverage. Accepted
parse witnesses are independently checked by main.py. No network is used.
"""

import argparse
import json
from itertools import product
from pathlib import Path

from util.bounded import cycle_parse, edges_for
from util.words import F, all_tail, full_envelope, productions, word


def tails():
    for length in (1, 2, 3, 4):
        successful = []
        for a in range(2, 73, 2):
            for b in (-5, -7):
                result = all_tail("B" * length, a, b)
                if result[0] == "success":
                    _, tail, target = result
                    source = "B" * length + "A" * tail
                    descending = full_envelope(productions(target, F(a), F(b)),
                                               productions(word(source), F(48), F(-5)), 47)
                    successful.append((a, b, tail, descending, target))
        print("cluster", length, successful, flush=True)


def scales():
    for core in (17, 23):
        successful, tested = [], 0
        for b, low, high in ((-5, F(5, 8), 54), (-7, F(7, 8), 72)):
            values = sorted({F(core * 2**i, 3**j) for i in range(1, 15)
                             for j in range(18) if low < F(core * 2**i, 3**j) < high})
            for a in values:
                for source in ("B", "BB", "BBB", "BBAAB"):
                    tested += 1
                    result = all_tail(source, a, b)
                    if result[0] != "success":
                        continue
                    _, tail, target = result
                    if full_envelope(productions(target, a, F(b)),
                                     productions(word(source + "A" * tail), F(48), F(-5)), 47):
                        successful.append((str(a), b, source, tail, target))
        print("core", core, "decisions", tested, "descending rows", successful, flush=True)


def graph_profile(core, outdir):
    values = [34, 68, 102] if core == 17 else [46, 92]
    states = {(F(a), F(b)) for a in values for b in range(-31, 32, 2)}
    graph, count = {}, 0
    for length in range(1, 9):
        for letters in product("AB", repeat=length):
            source = "".join(letters)
            for a, b in sorted(states):
                for end, target in edges_for(source, int(a), int(b), states):
                    graph.setdefault((int(a), int(b)), []).append((source, end, target))
                    count += 1
    print("graph", core, "scales", values, "edges", count, flush=True)
    tests = ("AAAABBAAB", "AABABAB", "AAAABBB", "BBAAB" + "A" * 11,
             "BBB" + "A" * 13, "BBB" + "A" * 23, "BBB" + "A" * 33,
             "BB" + "A" * 12, "BABBA" + "A" * 11, "BBAB" + "A" * 12)
    witnesses = []
    for source in tests:
        found = cycle_parse(source, graph)
        if found:
            nodes, edges = found
            laps = sum(len(block) for block, _, _ in edges) // len(source)
            witnesses.append((source, laps, nodes, edges))
        print("source", source, "covered", bool(found), flush=True)
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / f"parses_{core}.json").write_text(json.dumps(
        {"core": core, "scales": values, "edges": count, "witnesses": witnesses}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=("tails", "scales", "graph", "all"), default="all")
    parser.add_argument("--outdir", type=Path, default=Path(__file__).parent / "output")
    args = parser.parse_args()
    if args.profile in ("tails", "all"):
        tails()
    if args.profile in ("scales", "all"):
        scales()
    if args.profile in ("graph", "all"):
        for core in (17, 23):
            graph_profile(core, args.outdir)


if __name__ == "__main__":
    main()

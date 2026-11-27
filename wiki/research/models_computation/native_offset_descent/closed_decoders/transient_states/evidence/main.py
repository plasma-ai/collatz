"""Check transient decoder identities, full envelopes and uniform recurrence.

Run from the repository root:
    uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/main.py

Exact integers and Fraction only; dependencies: the repository's tools.Checker,
evidence_parser and local util. Default and --quick have the same coverage.
Expected runtime: under one minute. Checks stay active under python -O.
The prose induction and minimum bounds supply the infinite quantifiers.
This program does not prove universal ordinary-source coverage. The larger
bounded discovery profiles are separately reproducible with produce.py.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.bounded import macro_data
from util.words import (
    A,
    B,
    F,
    affine,
    all_tail,
    compose,
    decode,
    envelope,
    full_envelope,
    productions,
    recurrent_path,
    state,
    word,
)

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def digits(text):
    return tuple(map(int, text))


def finite_rows():
    rows = (
        ("A", "21"),
        ("BBA", "51212141"),
        ("BABBA", "5123211132141"),
        ("BBBBA", "51212171212141"),
        ("BAABBA", "512311131132141"),
        ("BAAABB", "512311111121244"),
    )
    thresholds = (F(2, 17), F(1215, 8177), F(171393, 1002575),
                  F(1215, 8177), F(1416585, 7909063), F(5450193, 8791295))
    for (source, text), threshold in zip(rows, thresholds, strict=True):
        target = digits(text)
        require(decode(source, 68, -7) == target, f"finite decoder {source}")
        require(
            compose(affine(target), state(68, -7))
            == compose(state(68, -7), affine(word(source))),
            f"affine identity {source}",
        )
        charges = productions(target, F(68), F(-7))
        require(envelope(charges, (F(204), F(-20)), 1), f"target envelope {source}")
        require((F(204), F(-20)) in charges, f"target maximum attained {source}")
        source_rows = productions(word(source), F(48), F(-5))
        require(envelope(source_rows, (F(216), F(-20)), 1), f"source envelope {source}")
        require((F(216), F(-20)) in source_rows, f"source maximum attained {source}")
        require(
            max((q + 20) / (204 - p) for p, q in charges if p < 204) == threshold,
            f"exact half-line threshold {source}",
        )


def transient_families():
    rows = (
        ("A", 68, -7, 68, -7, "21"),
        ("B", 68, -7, 34, -3, "512"),
        ("BB", 34, -3, 34, -3, "121712"),
        ("BA", 34, -3, 68, -7, "12141"),
        ("ABBA", 34, -3, 68, -7, "3211132141"),
        ("AABBA", 34, -3, 68, -7, "311131132141"),
        ("AAABB", 34, -3, 68, -7, "311111121244"),
    )
    for source, a, b, c, d, text in rows:
        target = digits(text)
        require(decode(source, a, b, c, d) == target, f"state decoder {source}")
        require(
            compose(affine(target), state(a, b))
            == compose(state(c, d), affine(word(source))),
            f"state affine identity {source}",
        )
    entry, loop = digits("512"), digits("121712")
    fixed = F(71, 101)
    slope, offset = affine(loop)
    require(slope == F(729, 16384), "transient loop contraction")
    require(slope * fixed + offset == fixed, "transient loop fixed point")
    require(F(454, 64) > fixed, "entry above loop fixed point at floor one")
    require(envelope(productions(entry + loop, F(68), F(-7)),
                     (F(204), F(-20)), 1), "entry and first loop envelope")
    for source in ("BA", "ABBA", "AABBA", "AAABB"):
        target = decode(source, 34, -3, 68, -7)
        require(target is not None, f"exit exists {source}")
        require(envelope(productions(entry + target, F(68), F(-7)),
                         (F(204), F(-20)), 1), f"entry and exit envelope {source}")
        for k in range(16):
            require(decode("B" + "BB" * k + source, 68, -7)
                    == entry + loop * k + target, f"finite induction calibration {source} {k}")
    target = decode("AAABB", 34, -3, 68, -7)
    ratio = max((p + q) / 196 for p, q in productions(target, F(34), F(-3)))
    require(ratio == F(1004345, 401408), "isolated exit charge counterexample")
    require(compose(affine((3,)), state(34, -3))
            == compose(state(F(34, 3), -1), affine(A)), "transient minus-one ladder entry")
    prefix, alternate_loop, suffix = digits("512121"), digits("712121"), digits("41")
    intermediate = compose(affine(prefix), state(68, -7))
    require(compose(affine(alternate_loop), intermediate)
            == compose(intermediate, affine(B + B)), "alternate even-cluster loop identity")
    require(compose(affine(suffix), intermediate)
            == compose(state(68, -7), affine(B + B + A)), "alternate even-cluster exit identity")
    fixed = F(265, 101)
    slope, offset = affine(alternate_loop)
    require(slope * fixed + offset == fixed, "alternate loop fixed point")
    require(envelope(productions(alternate_loop, F(1), F(0)), (F(3), F(1)), fixed),
            "alternate full loop envelope")
    require(envelope(productions(suffix, F(1), F(0)), (F(3), F(1)), fixed),
            "alternate full exit envelope")


def coupled_chain():
    prefix, loop, exit_word = digits("32111"), digits("52111"), digits("52112113415")
    intermediate = compose(affine(prefix), state(46, -5))
    require(compose(affine(loop), intermediate)
            == compose(intermediate, affine(B + A)), "H46 loop identity")
    require(compose(affine(exit_word), intermediate)
            == compose(state(46, -5), affine(word("BABBAB"))), "H46 exit identity")
    fixed = F(307, 71)
    slope, offset = affine(loop)
    require(0 < slope < 1 and slope * fixed + offset == fixed, "H46 loop contraction and fixed point")
    require(F(5589 * 47 - 155, 128) > fixed, "H46 entry above fixed point")
    require(envelope(productions(loop, F(1), F(0)), (F(3), F(1)), fixed), "H46 full loop envelope")
    require(envelope(productions(prefix + exit_word, F(46), F(-5)),
                     (F(138), F(-14)), 47), "H46 full exit envelope")
    require(envelope([(F(16767, 128), F(-337, 128))],
                     (F(138), F(-14)), 47), "H46 loop bound below entry charge")
    for k in range(16):
        require(decode("BA" * k + "BABBAB", 46, -5)
                == prefix + loop * k + exit_word, f"H46 induction calibration {k}")
    target = decode("BBBABB", 46, -5)
    require(target == digits("32112113114112275"), "finite H46 BBBABB row")
    require(full_envelope(productions(target, F(46), F(-5)),
                          productions(word("BBBABB"), F(48), F(-5)), 47),
            "finite H46 BBBABB complete envelope")


def uniform_recurrence():
    require(F(20, 7)**2 > 8, "signed A minimum bound")
    require(F(254, 51)**3 < 128, "rational B minimum bound")
    cycles = []
    for minimum in range(1, 50, 2):
        if minimum % 3 == 0:
            continue
        reason, labels, exponents, index = recurrent_path(minimum)
        require(reason in ("below", "repeat"), f"complete minimum decision {minimum}")
        if reason == "repeat" and index == 0:
            require(3 * sum(exponents) == 7 * len(exponents), f"cycle ratio {minimum}")
            cycles.append((tuple(labels), tuple(exponents)))
    expected = (
        ((7,61,71,157,143,265), (1,2,1,2,1,7)),
        ((11,67,151,277,233,25), (1,1,1,2,5,4)),
        ((19,79,169), (1,1,5)), ((23,85,89), (1,2,4)),
        ((29,47,121), (2,1,4)), ((31,97,49), (1,3,3)),
        ((37,53,65), (2,2,3)),
    )
    require(tuple(cycles) == expected, "complete seven-cycle classification")
    uniform, enlarged = set(), set()
    for labels, exponents in cycles:
        for value in labels:
            for b in (-5, -7):
                a = F(value - 101 * b, 11)
                enlarged.add((a, b))
                if a.denominator == 1:
                    uniform.add((int(a), b))
    require(uniform == {(48,-5),(52,-5),(54,-5),(70,-5),(66,-7),(72,-7),(78,-7)},
            "seven uniform maps")
    require(len(enlarged) == 54, "restricted denominator-eleven enlargement")
    for a, b in enlarged:
        require(decode("A", a, b) is not None, "uniform A word exists")
        require(decode("B", a, b) is not None or decode("BB", a, b) is not None,
                "uniform B or BB word exists")
    require(decode("BB", 70, -5) == digits("712121"), "noninteger fixed-point counterexample")
    require(compose(state(70, -5), (F(0), F(23, 101)))[1] == F(265, 101),
            "counterexample fixed-point image")
    target = decode("BB", 52, -5)
    require(productions(target, F(52), F(-5))[2] == (F(351), F(-29)),
            "uniform scale52 peak obstruction")
    target = decode("B", 66, -7)
    require(productions(target, F(66), F(-7))[2] == (F(891, 2), F(-85, 2)),
            "uniform scale66 peak obstruction")


def middle_gap_test():
    for j in range(1, 25):
        source = "B" + "A" * j + "BB"
        result = all_tail(source, 68, -7)
        if j <= 4:
            require(result[0] == "success", f"middle-gap decoder {j}")
            _, tail, target = result
            require(tail == (1 if j <= 2 else 0), f"middle-gap exact tail {j}")
            descending = full_envelope(productions(target, F(68), F(-7)),
                                       productions(word(source + "A" * tail), F(48), F(-5)), 47)
            require(descending == (j <= 3), f"middle-gap complete height {j}")
        elif j in (5, 6, 7, 8):
            require(result == ("count mismatch", 7, 11), f"middle-gap count failure {j}")
        elif j in (15, 16):
            require(result == ("count mismatch", 60, 95), f"middle-gap count failure {j}")
        else:
            require(result[0] == "other cycle" and result[2][0] == 1,
                    f"middle-gap signed fixed point {j}")


def saved_parses():
    for core in (17, 23):
        data = json.loads((Path(__file__).parent / "assets" / f"parses_{core}.json").read_text())
        allowed = [34, 68, 102] if core == 17 else [46, 92]
        require(data["core"] == core and data["scales"] == allowed, "parse asset domain")
        for source, laps, nodes, edges in data["witnesses"]:
            require(sum(len(edge[0]) for edge in edges) == laps * len(source), "parse lap count")
            for index, ((position, incoming), edge) in enumerate(zip(nodes, edges, strict=True)):
                block, outgoing, target = edge
                next_position, next_state = nodes[(index + 1) % len(nodes)]
                require(outgoing == next_state and (position + len(block)) % len(source) == next_position,
                        "parse state and position closure")
                require(all(c == source[(position + i) % len(source)] for i, c in enumerate(block)),
                        "parse consumes actual cyclic source")
                a, b = incoming
                c, d = outgoing
                require(a in allowed and b in range(-31, 32, 2) and a + b > 0,
                        "positive odd integral cut state")
                require(decode(block, a, b, c, d) == tuple(target), "saved parse affine decoder")
                bounds = macro_data(block)[3]
                require(full_envelope(productions(target, F(a), F(b)), bounds,
                                      8 if block[0] == "A" else 47), "saved parse complete height")


def main():
    evidence_parser(__doc__).parse_args()
    finite_rows()
    transient_families()
    coupled_chain()
    uniform_recurrence()
    middle_gap_test()
    saved_parses()
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())

"""Exact numerator peeling, carry identities and a finite rational-word test."""

import json
from itertools import combinations

from .checks import require
from .domains import v2, word_labels, word_point
from .fixtures import CONTROLS, cycle_data


def peel(S, n, E, m):
    """The unique positive exponent word, or the exact failure point."""
    require(isinstance(S, int) and S % 2, "decoder: isinstance(S, int) and S % 2")
    word, N = ([], S)
    for r in range(n - 1, 0, -1):
        difference = N - m**r
        if difference <= 0:
            return (
                None,
                {
                    "remaining_terms": r + 1,
                    "residual": N,
                    "reason": "nonpositive leading remainder",
                },
            )
        a = v2(difference)
        require(a >= 1, "decoder: a >= 1")
        word.append(a)
        N = difference // (1 << a)
    if N != 1:
        return (None, {"residual": N, "reason": "last coefficient is not one"})
    if sum(word) >= E:
        return (
            None,
            {"used_exponent": sum(word), "reason": "no positive closing exponent"},
        )
    word.append(E - sum(word))
    require(word_point(word, m, 1)[1] == S, "decoder: word_point(word, m, 1)[1] == S")
    return (word, None)


def compositions(E, n):
    for cuts in combinations(range(1, E), n - 1):
        pts = (0,) + cuts + (E,)
        yield [pts[i + 1] - pts[i] for i in range(n)]


def normalize(aa, m, c):
    x, S, D = word_point(aa, m, c)
    v = v2(x + c)
    Sstar = (S + D) // (1 << v)
    require(S + D == Sstar * (1 << v), "decoder: S + D == Sstar * (1 << v)")
    if m == 3 and c == 1:
        first_drop = next((i for i, a in enumerate(aa) if a >= 2))
        require(v == first_drop + 1, "decoder: v == first_drop + 1")
        A = 0
        rhs = (1 << sum(aa) - v) - 3 ** (len(aa) - v)
        for j, a in enumerate(aa):
            if j >= v:
                rhs += 3 ** (len(aa) - 1 - j) * (1 << A - v)
            A += a
        require(Sstar == rhs, "decoder: Sstar == rhs")
    target, failure = peel(Sstar, len(aa), sum(aa), m)
    record = {
        "source_word": aa,
        "source": str(x),
        "v": v,
        "S_star": Sstar,
        "word": target,
        "failure": failure,
    }
    if target is not None:
        ys, _, _ = word_labels(target, m, c)
        xs, _, _ = word_labels(aa, m, c)
        require(ys[0] == (x + c) / (1 << v), "decoder: ys[0] == (x + c) / (1 << v)")
        if m == 3 and c == 1:
            require(aa[-1] % 2 == 0, "decoder: aa[-1] % 2 == 0")
            require(
                target[-1] % 2 == (v - 1) % 2, "decoder: target[-1] % 2 == (v - 1) % 2"
            )
            delta = target[-1] - aa[-1] - v
            require(
                delta < 0 or (delta >= 1 and delta % 2 == 1),
                "decoder: delta < 0 or (delta >= 1 and delta % 2 == 1)",
            )
        record.update(
            {
                "target": str(ys[0]),
                "max_source": str(max(m * y + c for y in xs)),
                "max_target": str(max(m * y + c for y in ys)),
                "height_down": max(ys) < max(xs),
                "family_match": target[-1] >= aa[-1] + v,
                "same_cycle": set(xs) == set(ys),
            }
        )
    return record


def main():
    fixtures = []
    for name, labels, m, c, _ in CONTROLS:
        _xs, aa = cycle_data(labels, m, c)
        for j in range(len(aa)):
            aw = aa[j:] + aa[:j]
            _x, S, _D = word_point(aw, m, c)
            require(
                peel(S, len(aw), sum(aw), m)[0] == aw,
                "decoder: peel(S, len(aw), sum(aw), m)[0] == aw",
            )
            record = normalize(aw, m, c)
            record.update({"name": name, "seam": j})
            fixtures.append(record)
    tested, hits, proper, matched = (0, 0, 0, 0)
    bad_height = None
    first_proper = first_matched_failure = first_matched_success = None
    for n in range(2, 8):
        for E in range(n, 2 * n + 1):
            if 1 << E <= 3**n:
                continue
            for aa in compositions(E, n):
                tested += 1
                S = word_point(aa, 3, 1)[1]
                require(peel(S, n, E, 3)[0] == aa, "decoder: peel(S, n, E, 3)[0] == aa")
                d = normalize(aa, 3, 1)
                if d["word"] is not None:
                    hits += 1
                    if not d["same_cycle"]:
                        proper += 1
                        first_proper = first_proper or d
                        matched += d["family_match"]
                        if d["family_match"]:
                            if d["height_down"]:
                                first_matched_success = first_matched_success or d
                            else:
                                first_matched_failure = first_matched_failure or d
                        if not d["height_down"] and bad_height is None:
                            bad_height = d
    print(
        json.dumps(
            {
                "fixtures": fixtures,
                "rational_word_check": {
                    "n": [2, 7],
                    "E": "n..2n, 2^E>3^n",
                    "tested": tested,
                    "hits": hits,
                    "proper": proper,
                    "family_matched_proper": matched,
                    "first_proper": first_proper,
                    "first_height_failure": bad_height,
                    "first_matched_failure": first_matched_failure,
                    "first_matched_success": first_matched_success,
                },
            },
            indent=2,
        )
    )

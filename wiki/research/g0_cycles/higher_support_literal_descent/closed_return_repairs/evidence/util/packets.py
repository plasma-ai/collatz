"""Exact identities, complete packet fixtures and a finite chart selection test."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm

from words import (after, carry, cycle, decode, literal, orbit, primitive_period,
                   require, smooth_denominator, value, word_map)


def physical_maps(physical):
    maps = {}
    for label, row in physical.items():
        p, c, q = row["map"]
        maps[label] = F(p, q), F(c, q)
        require(after(literal(row["e"]), (F(8), F(1))) == maps[label],
                "actual heavy return")
        require(literal(row["f"]) == after((F(8), F(1)), maps[label]),
                "actual light return")
        k, a = row["counts"]
        require(len(row["e"]) == len(row["f"]) == k, "paired lengths")
        require((sum(row["e"]), sum(row["f"])) == (a + 3, a - 3),
                "paired clock totals")
    return maps


def physical_word(labels, physical):
    p, q = [], []
    for j, label in enumerate(labels):
        row = physical[label]
        p += row["e"] if j % 2 == 0 else row["f"]
        q += row["f"] if j % 2 == 0 else row["e"]
    require(len(labels) % 2 == 1, "odd number of physical exchanges")
    return p + q


def counts(labels, physical):
    return tuple(sum(physical[ch]["counts"][i] for ch in labels) for i in (0, 1))


def check_fixture(row, target, chart, physical):
    source = physical_word(row["labels"], physical)
    require(source == row["source_word"] and target == row["target_word"],
            "specified source and target words")
    require(primitive_period(source) == len(source), "original source primitive")
    sx, tx = cycle(source), cycle(target)
    half = len(source) // 2
    require(sx[0] == 8 * sx[half] + 1, "actual paired boundary")
    require(value(chart, sx[half]) == tx[0], "actual phase gives target start")
    forcing = lcm(*(x.denominator for x in sx))
    require(forcing == int(row["forcing"]), "source native conductor")
    for phases, word in ((sx, source), (tx, target)):
        for i, e in enumerate(word):
            x, y = forcing * phases[i], forcing * phases[(i + 1) % len(phases)]
            require(x.denominator == 1 and x.numerator % 2 == 1 and x > 0,
                    "positive odd native target and source")
            require(3 * x + forcing == 2**e * y, "every native edge and seam")
    require(primitive_period(target) < len(source), "original primitive rank drops")
    require([len(source), sum(source)] == row["source_counts"], "source counts")
    require([len(target), sum(target)] == row["target_counts"], "target counts")
    require(min(sx) == F(row["source_min"]) and min(tx) == F(row["target_min"]),
            "fixture minima")
    return sx, tx


def superblocks(data):
    physical, cert = data["physical"], data["superblock"]
    maps = physical_maps(physical)
    chart = tuple(map(F, cert["T"]))
    require(chart == (F(445, 48), F(205, 48)), "four-phase chart")
    require(set(cert["blocks"]) == {"ABC", "ACB", "BBB", "BBC", "CBC", "CCC", "ACCC"},
            "complete stated block set")
    for labels, word in cert["blocks"].items():
        require((len(word), sum(word)) == counts(labels, physical), "block counts")
        require(after(chart, word_map(labels, maps)) == after(literal(word), chart),
                "full block identity")
    relation = cert["four_phase_relation"]
    coeff = relation["numerators"]
    denominator = relation["denominator"]
    require(coeff == [15, -142, 3, 172] and denominator == 48, "four coefficients")
    require(sum(coeff) == denominator and all(coeff), "four nonzero affine weights")
    require((F(coeff[0] + 8 * coeff[1] + 6 * coeff[2] + 9 * coeff[3], denominator),
             F(coeff[1] + coeff[2] + 2 * coeff[3], denominator)) == chart,
            "four actual phase formula")
    for row in cert["fixtures"]:
        k, a = counts(row["labels"], physical)
        r = word_map(row["labels"], maps)
        word = decode(2**a * (chart[0] * r[1] + (1 - r[0]) * chart[1]), k, a)
        require(word is not None, "full fixture target decoded")
        sx, tx = check_fixture(row, word, chart, physical)
        phases = [sx[len(sx) // 2], sx[0], sx[1], sx[2]]
        require(sum(c * x for c, x in zip(coeff, phases)) / denominator == tx[0],
                "four actual phases, complete fixture")
        require(len(set(phases)) == 4, "distinct actual phases in fixture")
        require(primitive_period(word) == row["target_primitive_period"], "target primitive period")
    u, v = [r["source_word"] for r in cert["fixtures"][:2]]
    require(all(u != v[j:] + v[:j] for j in range(len(v))), "ABC differs from ACB cyclically")
    for row in cert["unit_paths"]:
        x = list(row["starts"])
        require(x == [8 * row["start_light"] + 1, row["start_light"]], "ordinary paired start")
        for j, ch in enumerate(row["labels"]):
            ws = [physical[ch]["e"], physical[ch]["f"]]
            if j % 2:
                ws.reverse()
            for strand, word in enumerate(ws):
                for e in word:
                    n = 3 * x[strand] + 1
                    require(n % 2**e == 0 and (n // 2**e) % 2 == 1, "ordinary exact exponent")
                    x[strand] = n // 2**e
                    require(x[strand] > 0, "ordinary positive path")
        require(x == row["ends"], "both ordinary path endpoints")
    for row in cert["controls"]:
        xs, word = orbit(row["multiplier"], row["forcing"], row["start"])
        require([len(word), sum(word)] == row["counts"], "original control counts")
        require(chart[0] * xs[0] + chart[1] * row["forcing"] == F(row["chart_value"]),
                "control chart value")
        require(len(word) < 2 * min(counts(ch, physical)[0] for ch in cert["blocks"]),
                "control lacks the original block decomposition")


def buffer(data):
    physical, outer = data["physical"], data["buffer"]
    maps = physical_maps(physical)
    cert = outer["certificate"]
    t, s = tuple(map(F, cert["T"])), tuple(map(F, cert["S"]))
    p, h = cert["P"], cert["H"]
    require(all(x > 0 and smooth_denominator(x) for x in t + s), "positive smooth buffer charts")
    require(s == after(literal(p), t), "buffer entry")
    require(after(s, maps["A"]) == after(literal(h), s), "arbitrary A interior")
    require((len(h), sum(h)) == (12, 17), "interior counts")
    exits = {r["label"]: r for r in cert["exits"]}
    require(set(exits) == {"CB", "CCB"}, "two declared exits")
    for label, row in exits.items():
        k, a = counts(label, physical)
        e = word_map(label, maps)
        require(after(t, e) == after(literal(row["V"]), t), "complete contraction loop")
        require(after(t, after(e, maps["A"])) == after(literal(row["Q"]), s), "complete exit")
        require((len(row["V"]), sum(row["V"])) == (k, a), "contraction counts")
        require((len(p) + len(row["Q"]), sum(p) + sum(row["Q"])) == (12 + k, 17 + a),
                "entry and exit counts")
    for row in outer["fixtures"]:
        labels, word = "", []
        for n, label in row["packets"]:
            labels += "A" * n + label
            word += exits[label]["V"] if n == 0 else p + h * (n - 1) + exits[label]["Q"]
        require(labels == row["labels"], "actual packet decomposition")
        check_fixture(row, word, t, physical)


def coverage(data, physical):
    charts = [tuple(map(F, row)) for row in data["charts"]]
    require(len(charts) == len(set(charts)) == data["chart_count"] == 46, "fixed selector library")

    def coefficients(labels):
        p = q = 1
        c = k = 0
        for ch in labels:
            rp, rc, rq = physical[ch]["map"]
            p, c, q = rp * p, rp * c + q * rc, rq * q
            k += physical[ch]["counts"][0]
        return p, c, q, k

    def selected(labels):
        for j in range(len(labels)):
            p, c, q, k = coefficients(labels[j:] + labels[:j])
            a = q.bit_length() - 1
            for u, t in charts:
                word = decode(u * c + (q - p) * t, k, a)
                if word is not None:
                    require(carry(word) == u * c + (q - p) * t, "whole target carry")
                    return True
        return False

    rows, hard = [], []
    for n in (1, 3, 5, 7, 9):
        tally = Counter()
        for chars in product("ABC", repeat=n):
            labels = "".join(chars)
            if labels != min(labels[j:] + labels[:j] for j in range(n)):
                continue
            if primitive_period(list(labels)) != n:
                continue
            tally["necklaces"] += 1
            p, c, q, k = coefficients(labels)
            d = q - p
            if d <= 0:
                continue
            word = physical_word(labels, physical)
            start = x = 8 * c + d
            minimum = x
            for e in word:
                numerator = 3 * x + d
                require(numerator % 2**e == 0, "coverage native edge")
                x = numerator // 2**e
                require(x > 0 and x % 2, "coverage positive odd phase")
                minimum = min(minimum, x)
            require(x == start, "coverage full source seam")
            if minimum <= d:
                continue
            require(primitive_period(word) == len(word), "coverage original primitivity")
            tally["positive_above_forcing"] += 1
            hit = selected(labels)
            tally["selected" if hit else "uncovered"] += 1
            if not hit and n == 5:
                hard.append(dict(labels=labels, counts=[2 * k, 2 * (q.bit_length() - 1)],
                                 light=str(F(c, d)), minimum=str(F(minimum, d)), source_word=word))
        rows.append(dict(length=n, counts=dict(tally)))
    require(rows == data["rows"], "complete finite selector census")
    require(hard == data["uncovered"], "three shortest uncovered sources")

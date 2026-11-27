"""Replay the exact finite witnesses for normalized quotient coupling.

Run with uv run --no-sync python -O <this file>, from any directory. All
arithmetic is integral or Fraction arithmetic. The full check includes complete
pair and sum covers on 6,475 quotients, packet graphs, and finite remainders.
--quick omits the large covers, the bounded raw-packet search and remainders;
it is not evidence for those clauses. No computation proves the open selector
or verifies the imported logarithm estimate. See the evidence index.
"""

import json
import math
import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from pathlib import Path

from tools import Checker, evidence_parser
from util.exact import (
    cross_min,
    cycle,
    delayed,
    dual,
    graph_cycles,
    packet_graph,
    pair_min,
    primitive,
    quotient_packets,
    quotients,
    small_pairs,
    source,
    strip,
    v2,
    v3,
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def content(word):
    r = s = 0
    for e in word:
        r = 3 * r + (1 << s)
        s += e
    return r


def replay(word):
    require(word and set(word) == {1, 2}, "binary word with both letters")
    ss = source(word)
    require(ss["D"] > 0 and ss["c"] > 0, "positive forcing")
    require(primitive(word), "primitive word")
    cuts, ts, us = quotients(word, ss)
    return ss, cuts, ts, us


def relation_carries(word, phases):
    ss, cuts, ts, us = replay(word)
    ids = [cuts.index(i) for i in phases]
    signs = [1, -1, 1, -1]
    require(len({ts[i - 1] for i in ids}) == 1, "common current depth")
    require(sum(z * us[i] for z, i in zip(signs, ids)) == 0, "relation")
    counts, parts = defaultdict(int), defaultdict(int)
    for z, i in zip(signs, ids):
        b = ts[i] + 1
        counts[b] += z
        parts[b] += z * us[(i + 1) % len(us)]
    require(all(x == 0 for x in counts.values()), "following count balance")
    require(sum(4**b * w for b, w in parts.items()) == 0, "weighted relation")
    h, hs = 0, []
    for b in range(min(parts), max(parts) + 1):
        require((h + parts[b]) % 4 == 0, "paid carry division")
        h = (h + parts[b]) // 4
        require(h % 3 == 0, "ternary carry divisibility")
        hs.append(h)
    require(h == 0, "terminal carry")
    return ss, parts, hs


def thresholds():
    require(sum(F(7, 10) ** j / math.factorial(j) for j in range(5)) > 2, "ln2 bound")
    require(F(10, 59) > F(1, 6), "log32/27 bound")
    require(F(4096, 16) > 220*F(7, 10), "unrestricted-depth threshold")
    require(F(17, 4096) < F(1, 16), "unrestricted-depth derivative")
    require(F(8, 5) * F(23, 20) * F(17, 20) ** 4 < 1, "depth frequency")
    require(F(2**15, 144) > 270 * F(7, 10), "homogeneous threshold")
    k, sq = 2**26, 2**13
    rhs = (14 + 16 * 26) * F(7, 10) + 2 * sq * 28 * F(7, 10)
    require(F(k, 144) > rhs, "count threshold")
    require(F(16, k) + (28 * F(7, 10) + 2) / sq < F(1, 144), "derivative")


def ordinary_counterexample():
    x, xs, es = 1789722051, [], []
    while x != 1:
        require(len(xs) < 100, "ordinary witness terminates within bound")
        xs.append(x)
        n = 3 * x + 1
        e = v2(n)
        es.append(e)
        x = n >> e
    xs.append(x)
    require(len(es) == 94, "ordinary witness length")
    rows = [(59, 9773, 2, 3665), (43, 7613, 2, 2855),
            (41, 3383, 1, 5075), (20, 5543, 1, 8315)]
    parts, counts = defaultdict(int), defaultdict(int)
    signs = [1, -1, 1, -1]
    for z, (i, u, b, v) in zip(signs, rows):
        require(es[i - 1] == 1 and xs[i] == 1 + 2 * u, "current depth paid")
        require(es[i:i + b] == [1] + [2] * (b - 1), "actual block")
        require(es[i + b] == 1, "following cut")
        require(xs[i + b] == 1 + 2 * 3 ** (b - 1) * v, "following depth paid")
        require(3 * u + 1 == 2 ** (2 * b - 1) * v, "quotient row")
        require(u % 6 == v % 6 == 5 and min(u, v) >= 5, "ordinary residues")
        parts[b] += z * v
        counts[b] += z
    require(sum(z * r[1] for z, r in zip(signs, rows)) == 0, "same-depth relation")
    require(dict(counts) == {2: 0, 1: 0}, "same counts")
    require(dict(parts) == {2: 810, 1: -3240}, "non-small carry")
    require(strip(810) == 5 and v2(16) == 4, "base exit of stripped carry")
    require([es[i] for i in (23, 25, 30, 50, 51)] == [3, 3, 4, 3, 4], "nonbinary exits")
    x, prefix = 27, []
    while len(prefix) < 18:
        prefix.append(x)
        n = 3 * x + 1
        x = n >> v2(n)
    require(prefix[2] == 31 and prefix[8] == 91, "same ordinary prefix")
    require((31 - 1) // 6 == (91 - 1) // 18 == 5, "equal cross-depth quotients")
    require(all(3 * a + 1 == 2 * b for a, b in zip([15, 23, 35], [23, 35, 53])), "base path")
    require(strip(17 - 11) == 1, "base pair")


def native_relations(words):
    word = words["relation40"]
    ss, cuts, ts, us = replay(word)
    require((ss["K"], ss["A"], ss["G"], ss["c"]) ==
            (40, 64, 124585, 50480223258439), "relation source constants")
    ids = [cuts.index(i) for i in (0, 10, 20, 30)]
    eps = [0] * len(us)
    for i, z in zip(ids, (1, -1, 1, -1)):
        eps[i] = z
    require(sum(e * u for e, u in zip(eps, us)) == 0, "closed relation")
    depths = [t + 1 for t in ts[-1:] + ts[:-1]]
    zs = dual(depths, eps)
    require(sum(zs) == 0 and math.lcm(*(z.denominator for z in zs)) == ss["G"], "full dual denominator")
    require(sum(e * ((3*u + ss['c']) >> v2(3*u + ss['c'])) for e, u in zip(eps, us)) == 416503971702, "relation not transported")
    blocks = [word[i:i + 10] for i in range(0, 40, 10)]
    require([content(w) for w in blocks] == [168737, 160961, 169709, 177485], "block contents")
    for length in (0, 1, 2, 3, 4, 5, 6, 12, 30, 100):
        delayed(length, blocks)
    for length in (0, 1, 6, 12, 30):
        graph = quotient_packets(sum(([2] * length + b for b in blocks), []))
        require(not graph["cycles"], "complete normalized packet graph acyclic")
        if length == 0:
            require((graph["states"], graph["internal_edges"], graph["maximum_exit_rank"]) == (4, 1, 2), "packet graph size")
    _, parts, hs = relation_carries(word, [0, 10, 20, 30])
    require(dict(parts) == {1: 555338628936, 2: -138834657234}, "original parts")
    require(hs == [138834657234, 0] and v2(hs[0]) == 1 and v3(hs[0]) == 8, "original carry")
    require(strip(hs[0]) < ss["c"] / F(10**6), "small stripped carry")
    for key in ("grid1", "grid4", "grid16", "grid32", "grid64"):
        w = words[key]
        n = len(w) // 4
        sx, _, hs = relation_carries(w, [0, n, 2*n, 3*n])
        require(min(strip(h) for h in hs if h) < sx["c"], "switch repair")
        if key == "grid16":
            require(max(map(abs, hs)) > 15 * sx["c"], "raw carry above 15c")
        if key == "grid64":
            require(max(map(abs, hs)) > 4 * 10**9 * sx["c"], "raw carry above 4e9c")
    w = words["tall1224"]
    sx, cuts, ts, us = replay(w)
    require((len(w), sum(w)) == (1224, 1940), "tall cell")
    require(139*sx["c"] < min(us) < 140*sx["c"], "large minimum quotient")
    require(min(sx["xs"]) > 67870*sx["c"], "large minimum phase")
    y = F(sx["xs"][0] + sx["xs"][612], 2*sx["c"])
    es, ys = [], []
    for _ in range(298):
        ys.append(y)
        n = 3*y + 1
        e = v2(n.numerator)
        es.append(e)
        y = n / (1 << e)
    require(es == w[:296] + [2, 3] and min(ys) > 68799, "tall midpoint exit")
    _, _, hs = relation_carries(w, [296, 602, 908, 1214])
    require(min(strip(h) for h in hs if h)*10**148 < sx["c"], "tall stripped carry")
    _, _, hs = relation_carries(w, [3, 309, 615, 921])
    require(all(h == 0 for h in hs), "zero-carry relation")


def four_mean(words):
    blocks = words["content_blocks"]
    require([content(w) for w in blocks] == [155129, 160961, 169709, 189149], "four contents")
    target = [int(e) for e in "1122122221"]
    require(sum(map(content, blocks)) == 4*content(target), "four-way content mean")
    ss, cuts, ts, us = replay(sum(blocks, []))
    require(ss["G"] == 1, "four-mean native forcing")
    ids = [cuts.index(i) for i in (0, 10, 20, 30)]
    require(all(ts[i-1] == 0 for i in ids), "four-mean depths")
    y = F(sum(ss["xs"][i] for i in (0, 10, 20, 30)), 4)
    u = F(sum(us[i] for i in ids), 4)
    require(y.denominator == u.denominator == 1 and y % 2 == u % 2 == 1, "four-mean integrality")
    require(u == 78649838540726688125 and y/ss["c"] == F(168737, 6487), "four-mean value")
    x = y.numerator
    for e in target:
        n = 3*x + ss["c"]
        require(v2(n) == e, "literal compressed row")
        x = n >> e
    require(x == y, "literal compressed closure")


def weighted_packets(words):
    """First test of rational weights: repeated supports, denominator <=4."""
    ss, _, ts, us = replay(words["relation40"])
    ds = [t+1 for t in ts[-1:] + ts[:-1]]
    groups = defaultdict(list)
    for i in range(len(us)):
        groups[ds[i], ds[(i+1) % len(us)]].append(i)
    graph = {}
    tested = 0
    for (a, b), ids in groups.items():
        for size in range(2, 5):
            for support in combinations_with_replacement(ids, size):
                if len(set(support)) < 2:
                    continue
                tested += 1
                total = sum(us[i] for i in support)
                if total % size:
                    continue
                u = total // size
                if u % 2 != 1 or (u+ss["c"]) % 3:
                    continue
                num = 3**a*u+ss["c"]
                if v2(num) != 2*b-1:
                    continue
                graph[a, u] = (b, num >> (2*b-1))
    require(tested > 0, "nonempty rational-weight test")
    require(not graph_cycles(graph), "bounded rational-weight graph acyclic")
    print("weighted packets:", tested, "supports,", len(graph), "states,",
          sum(v in graph for v in graph.values()), "internal edges")


def pair_cover(words):
    for key, expected in (("graph306", 424), ("cross306", 249)):
        ss, _, _, us = replay(words[key])
        if key == "graph306":
            n = abs(us[32]-us[34])
            require(n % 24 == 0 and n//24 < ss["c"], "initial paid 24 repair")
        got = small_pairs(us, 48*ss["c"])
        brute = {(i, j): strip(us[i]-us[j]) for i, j in combinations(range(len(us)), 2)
                 if strip(us[i]-us[j]) < 48*ss["c"]}
        require(got == brute and len(got) == expected, "exact cover calibration")
        best, zeros, _ = pair_min(us)
        require(not zeros and best[0] < ss["c"], "306-source difference repair")
    ss, _, _, us = replay(words["original15601"])
    best, zeros, _ = pair_min(us)
    d = best[0]
    require(not zeros and 5*ss["c"] < d < 6*ss["c"], "original minimum")
    require(v2(3*d+ss["c"]) == 2 and abs((3*d+ss["c"])//4-d) < 2*ss["c"], "original near-return")
    require(min(d, (3*d+ss["c"])//4) > ss["c"], "original endpoints")
    ss, cuts, ts, us = replay(words["pair15601"])
    c = ss["c"]
    require((ss["K"], ss["A"], ss["G"]) == (15601, 24727, 1), "counterexample cell")
    found = small_pairs(us, 48*c)
    require(set(found) == {(0, 6473)}, "complete relevant pair set")
    d = found[0, 6473]
    require(F(46688, 1000)*c < d < F(46689, 1000)*c, "pair size")
    require(d*pow(c, -1, 48) % 48 == 19, "pair residue")
    require([cuts[i] for i in (0, 6473)] == [0, 15596] and
            [ts[i-1] for i in (0, 6473)] == [2, 2], "both actual depths")
    require((v2(us[0]-us[6473]), v3(us[0]-us[6473])) == (1, 2), "pair payment")
    plus, _, _ = cross_min([(u, 0, i) for i, u in enumerate(us)] +
                           [(-u, 1, i) for i, u in enumerate(us)])
    require(411*c < plus < 412*c, "complete sum minimum")
    triple = strip(us[6466] + us[6474] - 2*us[6459])
    require(F(4696, 100000)*c < triple < F(4697, 100000)*c, "balanced triple repair")


def range_and_remainders(words):
    ss, _, ts, us = replay(words["depth11611"])
    require((ss["K"], ss["A"], ss["G"]) == (11611, 18403, 1), "range fixture cell")
    ds = [t+1 for t in ts[-1:] + ts[:-1]]
    groups = defaultdict(list)
    for i, u in enumerate(us):
        groups[ds[i], ds[(i+1) % len(us)]].append(u)
    require(len(groups) == 16 and min(us) > 251*ss["c"], "all depth pairs and high minimum")
    for key, vals in groups.items():
        require(len(vals) == (574 if key == (1, 1) else 283), "pair count")
        require(max(vals)-min(vals) > 6*ss["c"]*(1 << len(vals)), "pair range")
    balanced = runs = 0
    for k in range(2, 256):
        for a in range(k+1, 2*k):
            d = (1 << a) - 3**k
            if d > 0:
                w = [((i+1)*a)//k-(i*a)//k for i in range(k)]
                require(content(w) % d != 0, "balanced remainder")
                balanced += 1
    for k in range(2, 512):
        for n in range(1, k):
            m = k-n
            d = (1 << (n+2*m)) - 3**k
            if d > 0:
                r = 3**k + (1 << (n+2*m)) - (1 << (n+1))*3**m
                require((r % d == 0) == ((3**n-2**n) % d == 0), "two-run formula")
                require(r % d != 0, "two-run remainder")
                runs += 1
    require((balanced, runs) == (13419, 54038), "complete finite domains")


def controls():
    expected = [(3, -1, 5, [1, 2]), (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
                (5, 1, 13, [1, 1, 5]), (5, 1, 17, [1, 3, 3]),
                (3, 1, -1, [1]), (3, 1, -5, [1, 2]),
                (3, 1, -17, [1, 1, 1, 2, 1, 1, 4])]
    for m, c, x, word in expected:
        require(cycle(m, c, x)["word"] == word, "signed/multiplier control")
    word = sum(([1]+[2]*(s-1) for s in [1]*11+[5]*6), [])
    ss, _, _, us = replay(word)
    require(ss["c"] == 420491770248316829, "mod5 forcing")
    require({u*pow(ss["c"], -1, 5) % 5 for u in us} == {4}, "closed mod5 concentration")


def main():
    args = evidence_parser(__doc__).parse_args()
    words = json.loads((Path(__file__).parent / "assets" / "words.json").read_text())
    checker = Checker()
    jobs = [("rational threshold certificates", thresholds),
            ("one ordinary orbit and its paid non-small carry", ordinary_counterexample),
            ("closed relations, delayed exits, packets and carries", lambda: native_relations(words)),
            ("literal four-way content compression", lambda: four_mean(words)),
            ("rational packet weights with denominator at most four", lambda: weighted_packets(words)),
            ("signed controls and modular concentration", controls)]
    if not args.quick:
        jobs += [("complete native pair and sum covers", lambda: pair_cover(words)),
                 ("range fixture and finite remainders", lambda: range_and_remainders(words)),
                 ("raw packets of sizes two through five", lambda: require(
                     (lambda g: g["union_means"] == 12955 and not g["union_cycles"])(
                         packet_graph(words["relation40"], 5)), "bounded raw-packet graph"))]
    else:
        print("QUICK: large covers, raw packets and finite remainders omitted")
    for name, job in jobs:
        job()
        checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())

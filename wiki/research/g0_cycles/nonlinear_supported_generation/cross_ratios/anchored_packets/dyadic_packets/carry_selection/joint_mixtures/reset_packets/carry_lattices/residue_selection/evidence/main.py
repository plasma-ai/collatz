"""Author evidence for residue suppliers and the fixed-parse affine boundary.

From the repository root: uv run --no-sync python -O <this path>.
Default and --quick check the same exact certificates, native/open controls,
and all 41580 target pairs. Integer/Fraction arithmetic; standard library and
the shared tools harness. Typically under ten seconds. No search cache is a
premise. The unbounded statements use the written commutation and modular
proofs; finite samples do not prove them. Coarsening experiments are separately
reproducible with produce.py and are not premises of the supplier theorems.
Writes only ignored output/. This is author checking, not independent review.
"""

import json
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "util"))
from arithmetic import (BLOCKS, Q, carry, det, guarded, integer_prefix,
                        literal_states, ordinary_floor, prefix, require,
                        strip, verify_map)
from common_maps import enumerate_maps


def asset(name):
    return json.loads((ROOT / "assets" / name).read_text())


def boundary(lam, mu, floor=Q(17)):
    require(Q(81, 256) < lam < 1, "interior boundary slopes")
    require((lam - Q(81, 256)) * floor + mu - Q(175, 256) > 0,
            "boundary above actual fourth source phase")
    require((1 - lam) * floor - mu > 0 and lam * floor + mu > 1,
            "boundary below source, positive and nonunit")


def payment(lam, mu, residue, prime=5):
    q = lcm(lam.denominator, mu.denominator)
    a, b = int(q * lam), int(q * mu)
    require(q % prime == 0 and q % prime**2 != 0, "one unpaid prime power")
    require(strip(q) == prime and a % prime != 0, "denominator support")
    require((a * residue + b) % prime == 0, "actual residue payment")


def suppliers():
    data = asset("binary_suppliers.json")
    for language in ("uv", "wv"):
        rows = data[language]
        require(set(rows["records"]) == set(map(str, range(5))), "all residues")
        for r, rec in rows["records"].items():
            lam, mu = map(Q, rec["H"])
            boundary(lam, mu)
            payment(lam, mu, int(r))
            for u, v, inds in zip(rows["source"], rec["targets"], rec["guards"]):
                require(carry(u) % 5 == det(u) % 5 == 0, "identity modulo five")
                verify_map(u, v, lam, mu, inds)
    for row in data["uv"]["ordinary_open"]:
        xs = literal_states(row["source_word"], row["source"][0])
        ys = literal_states(row["target_word"], row["target"][0])
        require(xs == row["source"] and ys == row["target"], "open exact states")
        lam, mu = map(Q, data["uv"]["records"][str(row["residue"])]["H"])
        require(ys[0] == lam * xs[0] + mu and ys[-1] == lam * xs[-1] + mu,
                "open endpoints")
        require(max(ys) < max(xs) and xs[0] != xs[-1], "open peak, no closure")
    for row in data["uv"]["native_samples"].values():
        k = row["offset"]
        xs = literal_states(row["source_word"], row["native_source"][0], k)
        ys = literal_states(row["target_word"], row["native_target"][0], k)
        require(xs == row["native_source"] + [xs[0]], "native source closure")
        require(ys == row["native_target"] + [ys[0]], "native target closure")
        require(k > 1 and gcd(k, 5) == 1 and min(xs) >= 17 * k,
                "native scope")
        require(max(ys) < max(xs), "native peak")


def two_prime():
    for p, lam, mu, s, margin in (
        (5, Q(29, 45), Q(-16, 45), "221122", Q(27, 20)),
        (7, Q(17, 21), Q(-4, 21), "213121", Q(6, 7)),
    ):
        v = tuple(map(int, s))
        require(mu == lam - 1, "commutation with exponent one")
        verify_map(BLOCKS[1], v, lam, mu, [0] * 7)
        boundary(lam, mu)
        payment(lam, mu, p - 1, p)
        require(min(17 - a * (17 * lam + mu) - b for a, b in prefix(v)) == margin,
                "base peak margin")
        for t in (2, 3, 4, 5, 6, 17, 100):
            u, z = (2,) * 4 + (1,) * t, v + (1,) * (t - 2)
            require(carry(z) == lam * carry(u) + mu * det(u), "tail formula sample")
    require(carry((2,) * 4) == det((2,) * 4) == 175, "four twos")
    for modulus, order in ((25, 10), (7, 6), (175, 30)):
        a = 3 * pow(2, -1, modulus) % modulus
        require(pow(a, order, modulus) == 1
                and all(pow(a, j, modulus) != 1 for j in range(1, order)),
                "exact modular order")
    # Finite checks accompany the symbolic, order-independent modulo125 proof.
    for n in range(1, 7):
        for ks in product((1, 2, 3), repeat=n):
            k = sum(ks)
            if k % 5:
                continue
            w = sum(((2,) * 4 + (1,) * (2 * j) for j in ks), ())
            inv = pow(2, -sum(w), 125)
            require(3**len(w) * inv % 125 == (1 + 25 * (3 * n + 4 * (k // 5))) % 125,
                    "even-run slope")
            require((carry(w) + det(w)) * inv % 125 == 100 * n % 125,
                    "even-run translation")


def floors_and_macro():
    require([ordinary_floor(u) for u in BLOCKS] == [7681, 1537, 7681],
            "least ordinary prefix anchors")
    floor = Q(4177, 81)
    for r, row in asset("three_type_cover.json").items():
        lam, mu = map(Q, row["H"])
        boundary(lam, mu, floor)
        payment(lam, mu, int(r))
        q = lcm(lam.denominator, mu.denominator)
        for u, v in zip(BLOCKS, row["targets"]):
            inds = guarded(integer_prefix(u), v, int(q * lam), int(q * mu), q, floor)
            require(inds is not None, "source-floor complete guard")
            verify_map(u, v, lam, mu, inds, floor)
    row = asset("macro.json")
    lam, mu = map(Q, row["H"])
    verify_map(row["source"], row["target"], lam, mu, row["guards"])
    require(row["source"] == list(BLOCKS[2] * 2), "whole doubled block")
    require(sum(row["target"][:len(BLOCKS[2])]) == 15, "changed internal clock")
    for name in ("higher_adic_cover_ordinary_floor.json", "joint_175_cover_ordinary_floor.json"):
        rows = asset(name)
        require(len(rows["literal_examples"]) == (12 if name.startswith("higher") else 0),
                "complete retained literal-pair input")
        for u, saved in zip(rows["source"], rows["floors"]):
            x = ordinary_floor(u)
            require(x == Q(saved) and min(literal_states(u, int(x))) >= 17,
                    "coarsened ordinary-prefix floor")
        for rec in rows["literal_examples"]:
            lam, mu = map(Q, rec["H"])
            q = lcm(lam.denominator, mu.denominator)
            indices = (0, rec["contracting_index"])
            guards = []
            for i, v in zip(indices, rec["targets"]):
                u = rows["source"][i]
                require((len(u), sum(u)) == (len(v), sum(v)), "coarsened clock")
                require(carry(v) == lam * carry(u) + mu * det(u), "coarsened literal pair")
                guards.append(guarded(integer_prefix(u), v, int(q * lam), int(q * mu),
                                      q, Q(rows["floors"][i])))
            require(None in guards, "no complete guard for retained coarsening pair")


def counterexamples():
    b, r = tuple(map(int, "11113213")), tuple(map(int, "31311112"))
    c, d = carry(b + r), det(b + r)
    x = carry(b) * det(r) - carry(r) * det(b)
    require((c, d, x, det(b)) == (380524129, 24062143, -48124286, 1631),
            "split counterexample exact input")
    require(x % d == 0 and c % d != 0 and Q(c, d) == Q(25793, 1631),
            "lost block-conductor factor")
    require(2**sum(b) * x == d * (carry(b) - det(b) * Q(c, d)), "split identity")
    us = [tuple(map(int, w)) for w in ("1115", "1151")]
    for a, b, q, vs, residue in (
        (31, 1, 30, ("1124", "1241"), 4),
        (31, 19, 60, ("1133", "2132"), 1),
        (9, 13, 20, ("2213", "1241"), 3),
    ):
        for u, s in zip(us, vs):
            v = tuple(map(int, s))
            require(q * carry(v) == a * carry(u) + b * det(u), "different paid residues")
            require(carry(u) % 5 == det(u) % 5 == 0, "degenerate source equations")
        payment(Q(a, q), Q(b, q), residue)
    weights = (Q(1, 3), Q(1, 2), Q(1, 6))
    require(sum(a * x for a, x in zip(weights, (23, 37, 29))) == 31, "hull witness")
    require(literal_states((1, 2, 2), 23, 5) == [23, 37, 29, 23], "source dictionary")
    require(literal_states((1, 3, 1), 31, 5) == [31, 49, 19, 31], "target dictionary")
    require(max(2**e for e in (1, 2, 2)) < 8, "one-step moment obstruction")
    for m, k, word, start in (
        (3, -1, (1,), 1), (3, -1, (1, 2), 5),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), 17),
        (5, 1, (1, 1, 5), 13), (5, 1, (1, 3, 3), 17),
        (3, 1, (2,), 1),
    ):
        xs = literal_states(word, start, k, m)
        require(xs[-1] == start, "native control closure")
        if (m, k) == (3, -1):
            require(literal_states(word, -start) == [-x for x in xs], "negative plus control")


def native(maps):
    out = []
    sources = asset("native_sources.json")
    require(len(sources) == 3, "three exact native inputs")
    counts = ((57, 187, 28), (58, 192, 29), (61, 196, 29))
    for row, minimum, expected in zip(sources, (207, 249, 244), counts):
        w = tuple(row["source"])
        require(w == sum((BLOCKS[i] for i in row["kinds"]), ()), "native source parse")
        require(tuple(row["kinds"].count(i) for i in range(3)) == expected,
                "native source type counts")
        require(len(row["kinds"]) == row["N"] and sum((2, 1, 3)[i] for i in row["kinds"]) == row["K"],
                "native source counts")
        x = Q(carry(w), det(w))
        require(x == Q(row["x"]), "native anchor")
        k = x.denominator
        require(k > 1 and gcd(k, 35) == 1, "native class, not ordinary")
        xs = literal_states(w, x.numerator, k)
        require(xs[-1] == xs[0] and min(xs) > minimum * k, "high native closure")
        r5, r7 = (x.numerator * pow(k, -1, p) % p for p in (5, 7))
        require(r5 == 2, "residue two")
        record = dict(N=row["N"], K=row["K"], residue5=r5, residue7=r7)
        if r7 == 6:
            target = sum(((2, 1, 3, 1, 2, 1) + (1,) * (len(BLOCKS[i]) - 6)
                          for i in row["kinds"]), ())
            y = Q(17 * xs[0] - 4 * k, 21)
            require(y.denominator == 1, "native prime-seven payment")
            ys = literal_states(target, int(y), k)
            require(ys[-1] == ys[0] and min(ys) > k and max(ys) < max(xs), "native descent")
            record["target_peak_ratio"] = str(Q(max(ys), max(xs)))
        else:
            require((row["N"], row["K"], r7) == (286, 405, 3), "joint native input")
            require(x.numerator * pow(k, -1, 175) % 175 == 52, "joint residue")
            require(all((k * (Q(z["H"][0]) * x + Q(z["H"][1]))).denominator != 1
                        for z in maps), "all eventual maps unpaid on native input")
        out.append(record)
    return out


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for function in (suppliers, two_prime, floors_and_macro, counterexamples):
        try:
            function()
        except (ValueError, ArithmeticError, KeyError) as error:
            checker.check(function.__name__, False, str(error))
        else:
            checker.check(function.__name__, True)
    try:
        maps = enumerate_maps()
        rows = native(maps)
    except (ValueError, ArithmeticError, KeyError) as error:
        checker.check("complete common-map panel and joint native controls", False, str(error))
    else:
        checker.check("complete common-map panel and joint native controls", True)
        output = ROOT / "output"
        output.mkdir(exist_ok=True)
        (output / "maps.json").write_text(json.dumps(maps, indent=2) + "\n")
        (output / "native.json").write_text(json.dumps(rows, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())

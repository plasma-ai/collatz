"""Independent finite inputs and checks for ring and affine constructions."""

from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, lcm

from flint import fmpq_poly, fmpz_poly

from . import compiler, repairs, ring
from .checks import require

EXPECTED = {
    (13, 8): (99, 3),
    (15, 8): (429, 0),
    (16, 9): (715, 0),
    (17, 9): (1430, 0),
    (17, 10): (1144, 0),
    (19, 10): (4862, 0),
    (18, 11): (1768, 0),
    (19, 11): (3978, 0),
    (20, 11): (8398, 0),
    (21, 11): (16796, 0),
    (23, 12): (58786, 2),
}
ELIGIBLE = {
    "1111101011000": (380023, 233),
    "1111011100100": (363713, 233),
    "1111001011010": (1631, 1631),
    "11111110010111001000000": (15645226335711834104417, 41137),
    "11101101010011000010110": (1533663998231, 41137),
}


@cache
def data_for(p, k):
    # This is only an in-process reuse of freshly calculated data. No file
    # or success record is read; every invocation of main starts from words.
    return ring.inspect_type(p, k)[0]


def necklaces_and_ideals():
    for k in range(2, 8):
        for p in range(k + 1, 2 * k):
            if gcd(p, k) != 1:
                continue
            direct = set()
            for js in combinations(range(p), k):
                positions = set(js)
                w = "".join("1" if j in positions else "0" for j in range(p))
                direct.add(max(w[j:] + w[:j] for j in range(p)))
            generated = list(ring.necklaces(p, k))
            require(len(generated) == len(set(generated)), "duplicate necklace")
            require(
                set(generated) == direct, "prefix recursion versus direct combinations"
            )
            f = fmpz_poly([-2] + [0] * (k - 1) + [1])
            for w in generated:
                v = ring.polynomial(w)
                require(
                    abs(int(ring.matrix(v).det()))
                    == abs(int(f.resultant(fmpz_poly(v)))),
                    "determinant versus resultant",
                )
    found = {}
    total = 0
    for (p, k), (count, eligible) in EXPECTED.items():
        row = data_for(p, k)
        require(
            len(row["data"]) == count and len(row["eligible"]) == eligible,
            f"census count at {(p, k)}",
        )
        require(
            not row["hits"],
            f"nonrotation divisibility from eligible source at {(p, k)}",
        )
        for i in row["eligible"]:
            source = row["data"][i]
            found[source["w"]] = (source["norm"], source["conductor"])
        for group in row["classes"]:
            for j in group[1:]:
                a, b = row["data"][group[0]], row["data"][j]
                require(
                    ring.divides(a["v"], b["v"]) and ring.divides(b["v"], a["v"]),
                    "HNF associate class has both exact quotients",
                )
        if k >= 9:
            total += count
    require(found == ELIGIBLE, "five exact norm-eligible witnesses")
    require(total == 97877, "complete k=9..12 domain")
    require(
        len(data_for(23, 12)["width_counterexamples"]) == 10,
        "width-class failure count",
    )
    return {"necklaces_k9_to_k12": total, "eligible_sources": len(found)}


def balance_and_arithmetic():
    wa, wb = "11110000110110110001100", "11110011000110011001100"
    pa, pb = map(fmpq_poly, (ring.polynomial(wa), ring.polynomial(wb)))
    f = fmpq_poly([-2] + [0] * 11 + [1])
    u = fmpq_poly([1, 0, -1, 0, 1])
    v = fmpq_poly([-1, 0, -1, 0, 0, 0, 1, 0, 1])
    require(
        u * v % f == 1 and u * pb % f == pa and v * pa % f == pb,
        "explicit inverse associate certificates",
    )
    for w, peak, width in ((wa, 60005200, 37), (wb, 60194740, 33)):
        D, nums = ring.orbit(w)
        ds = [
            12 * j - 23 * i
            for i, j in enumerate(j for j, bit in enumerate(w) if bit == "1")
        ]
        require(
            D == 7857167 and max(nums) == peak and max(ds) - min(ds) == width,
            "width versus complete maximum counterexample",
        )
        require(
            abs(int(ring.matrix(ring.polynomial(w)).det())) == 799609375,
            "associate norm",
        )
    require(
        (2**13 - 3**7) % (2**5 - 3**3) == 0, "different-type full divisor inheritance"
    )
    require(
        (2**33 - 3**19) // gcd(5, 2**33 - 3**19) == 1485534625,
        "noncoprime gcd cofactor",
    )
    for p in range(2, 15):
        for k in range(1, p):
            Q, A = 2**p, 3**k
            if Q <= A:
                continue
            for a in range(1, 12):
                sigma = (Q**a - A**a) // (Q - A)
                require(gcd(sigma, Q - A) == gcd(a, Q - A), "exact repetition gcd")
    return {"balance_words": [wa, wb]}


def localized_quotients():
    for (p, k), (_, eligible) in EXPECTED.items():
        if not eligible:
            continue
        row = data_for(p, k)
        D, data = row["D"], row["data"]
        f = fmpq_poly([-2] + [0] * (k - 1) + [1])
        for i in row["eligible"]:
            g, inv, _ = fmpq_poly(data[i]["v"]).xgcd(f)
            require(g == 1, "source invertible in the coprime rational algebra")
            for j, target in enumerate(data):
                if i == j:
                    continue
                h = inv * fmpq_poly(target["v"]) % f
                require(
                    any(gcd(int(c.denominator), D) > 1 for c in h),
                    "no full-D localized target in stated finite domain",
                )
    native = []
    for base, src, dst, q0, coeffs, peaks in (
        (5, "1110000", "1100100", 5, [1, 0, 1], (208, 108)),
        (3, "11101100", "11011010", 35, [11, 8, 9, -3, 1], (1004, 842)),
    ):
        k = src.count("1")
        f = fmpq_poly([-2] + [0] * (k - 1) + [1])
        a, b = map(fmpq_poly, (ring.polynomial(src), ring.polynomial(dst)))
        require(
            a * fmpq_poly(coeffs) % f == q0 * b, "literal scalar polynomial identity"
        )
        D, ns = ring.orbit(src, base)
        Dt, nt = ring.orbit(dst, base)
        s = D // gcd(D, ns[0])
        require(D == Dt and gcd(q0, D) == 1, "full scalar modulus")
        require(all(s * n % D == 0 for n in ns + nt), "native scalar examples")
        require((s * max(ns) // D, s * max(nt) // D) == peaks, "complete scalar maxima")
        native.append((base, s, peaks))
    return {"native_scalar_examples": native}


def offset_pairs():
    pairs = linked = descents = 0
    for k in range(2, 13):
        for p in range(k + 1, 2 * k):
            if 2**p <= 3**k or gcd(p, k) != 1:
                continue
            data = data_for(p, k)["data"]
            eligible = [d for d in data if d["conductor"] <= 200]
            for i, a in enumerate(eligible):
                for b in eligible[i + 1 :]:
                    s = lcm(a["conductor"], b["conductor"])
                    if s > 200 or gcd(s, 6) != 1:
                        continue
                    pairs += 1
                    ab = b["norm"] % a["norm"] == 0 and ring.divides(a["v"], b["v"])
                    ba = a["norm"] % b["norm"] == 0 and ring.divides(b["v"], a["v"])
                    if ab or ba:
                        linked += 1
                        descents += (ab and b["maxnum"] < a["maxnum"]) or (
                            ba and a["maxnum"] < b["maxnum"]
                        )
    require(
        (pairs, linked, descents) == (34, 12, 0), "bounded coprime offset-pair domain"
    )
    return {"pairs": pairs, "linked": linked, "descending_links": descents}


def affine_compiler():
    results = {}
    for args, expected in (
        ((1, 0, 1), (5, 5, 0)),
        ((2, 1, 2), (31, 19, 0)),
        ((3, 2, 3), (349, 90, 16)),
        ((3, 1, 3), (77, 41, 2)),
        ((3, 2, 4), (437, 125, 26)),
    ):
        row = compiler.test(*args)
        require(
            (row["dyadic"], row["native_on_prefix"], len(row["strict_caps"]))
            == expected,
            f"exhaustive compiler count at {args}",
        )
        for accepted in row["strict_caps"]:
            require(
                Fraction(accepted["cap_threshold"]) < accepted["source_residue"],
                "every accepted map capped on the full ordinary unit cylinder",
            )
        results[args] = row
    for args, ab in (
        ((3, 2, 3), ("59/32", "39/32")),
        ((3, 1, 3), ("4345/2048", "-1155/2048")),
        ((3, 2, 4), ("3769/2048", "2109/2048")),
    ):
        require(
            any((r["a"], r["b"]) == ab for r in results[args]["strict_caps"]),
            "stated affine map is actually constructed by the compiler",
        )
    return {str(k): len(v["strict_caps"]) for k, v in results.items()}


def tail_repairs():
    repairs.check_decode_cutoff()
    repairs.check_controls()
    first = repairs.verify_family(
        4345, -1155, 2048, {1: "1001110111011", 3: "101110011011100"}, [1, 3, 3]
    )
    second = repairs.verify_family(
        3769, 2109, 2048, {2: "10111010101110", 4: "1010110011101010"}, [2, 4]
    )
    require(
        (first["s"], first["source_max"], first["target_max"])
        == (1170495537221, "451436216681842", "370716469103644"),
        "first repair witness",
    )
    require(
        (second["s"], second["source_max"], second["target_max"])
        == (686321335, "24618923846", "11636101934"),
        "second repair witness",
    )
    return {"tail_pair_13": first, "tail_pair_24": second}

"""Exact first test of fixed-count endpoint intervals and interior occupancy.

All constructions retain the original band, prefix, current residue, and
canonical ownership. Two independent endpoint congruences reconstruct the
original and straightened sets. No integer orbit census is used.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
from locations import OUTPUT, REPO, ASSETS


HERE = OUTPUT
PRIOR = OUTPUT
ROOT = REPO


def need(value, message):
    if not value:
        raise AssertionError(message)


def ceildiv(n, d):
    return -(-n // d)


def state(word, q=3):
    j = k = c = 0
    for d in word:
        c = 2 ** (d + 1) * c + 2**d * q**k
        j += d + 1
        k += d
    return j, k, c


@lru_cache(None)
def extrema(n2, n3, q=3):
    j, k, low = state((2,) * n2 + (3,) * n3, q)
    jj, kk, high = state((3,) * n3 + (2,) * n2, q)
    need((j, k) == (jj, kk) and low <= high, "sorted extrema")
    a2, a3 = Q(8, q**2), Q(16, q**3)
    h2, h3 = Q(4, q**2 - 8), Q(8, q**3 - 16)
    need(
        Q(high - low, q**k)
        == (h2 - h3) * (1 - a2**n2) * (1 - a3**n3),
        "exact interval width",
    )
    return j, k, low, high


def kb(b, q=3):
    k = 0
    while q**k <= 2 ** (b + 1):
        k += 1
    return k


def replay(p, target, q=3, sign=1):
    z = p
    w = []
    k = 0
    while k < target:
        d = 3 if (2 * z - sign) % q**3 == 0 else 2
        need((2 * z - sign) % q**d == 0, "canonical inverse divisibility")
        z = 2**d * ((2 * z - sign) // q**d)
        need(z >= 4 and z % 2 ** (d + 1) == 2**d, "inverse guards")
        w.append(d)
        k += d
    return tuple(w), z


def forward(y, n, q=3, sign=1):
    w = []
    for _ in range(n):
        d = (y & -y).bit_length() - 1 if y > 0 else -1
        if d not in (2, 3):
            return None
        w.append(d)
        numer = q**d * y + sign * 2**d
        need(numer % 2 ** (d + 1) == 0, "integer forward block")
        y = numer // 2 ** (d + 1)
    return y, tuple(reversed(w))


def core_bounds(lo, hi, n2, n3, q=3, sign=1):
    """Input interval [lo,hi); result is inclusive integer core endpoints."""
    j, k, cmin, cmax = extrema(n2, n3, q)
    shift_min, shift_max = sorted((-sign * cmin, -sign * cmax))
    return (
        ceildiv(2**j * lo + shift_max, q**k),
        ceildiv(2**j * hi + shift_min, q**k) - 1,
    )


def inside_core(p, word, oldest, b, q=3, sign=1):
    lo, hi = core_bounds(2**b, 2 ** (b + 1), word.count(2), word.count(3), q, sign)
    return lo <= oldest <= hi


def elementary_tests():
    words_checked = 0
    for q in (3, 5):
        for n in range(1, 13):
            for word in product((2, 3), repeat=n):
                j, k, c = state(word, q)
                jj, kk, cmin, cmax = extrema(word.count(2), word.count(3), q)
                need((j, k) == (jj, kk) and cmin <= c <= cmax, "all-order extrema")
                words_checked += 1
    # Exact universal sufficient inequalities used at all selected labels.
    need(4096 > 64 * 54, "interior margin dominates every deposit variation")
    need(3**8 < 2**13, "b>=12 implies K_b>=9 and J>=12")
    need(Q(27, 16) < Q(31, 16), "first crossing stays below upper interior edge")
    need(Q(9, 8) > Q(17, 16), "one more block clears lower interior edge")
    need(Q(27, 16) * Q(17, 16) + Q(1, 16) < Q(31, 16), "one more block remains interior")
    # Nonvacuous boundary. The mixed word has a literal positive endpoint.
    boundary_word = (2, 3, 2)
    p, y = 1292, 604
    need(forward(y, 3) == (p, boundary_word), "boundary history")
    lo, hi = core_bounds(1292, 1300, 2, 1)
    need(not lo <= y <= hi, "boundary exception cannot be discarded")
    # Same one-sided interval construction must retain the signed positive cycle.
    signed = []
    for n in (1, 2, 5, 12):
        word, y = replay(4, 2 * n, sign=-1)
        need(word == (2,) * n and y == 4, "signed P5 cycle remains")
        lo, hi = core_bounds(4, 5, n, 0, sign=-1)
        need(lo <= 4 <= hi, "signed cycle remains in core")
        signed.append([n, lo, hi])
    # Quinary ordinary lattice and the missing no-skip occupancy premise.
    quinary = []
    for y, d, p in ((28, 2, 88), (280, 3, 2188)):
        need(forward(y, 1, q=5) == (p, (d,)), "quinary ordinary block")
        need(y % 3 == p % 3 == 1, "quinary lattice")
        lo, hi = core_bounds(p, p + 1, d == 2, d == 3, q=5)
        need(lo <= y <= hi, "quinary core retains block")
        need(p.bit_length() - y.bit_length() >= 2, "quinary skips bands")
        quinary.append([y, p, lo, hi])
    return dict(words_checked=words_checked, mixed_boundary=dict(p=1292, oldest=604, core=core_bounds(1292, 1300, 2, 1)), signed=signed, quinary=quinary)


def prefix_test(b, prefix):
    """Original CRT in v versus independent full-word binary lift in y."""
    jp, kp, cp = state(prefix)
    target = kb(b)
    rem = target - kp
    x = 2**b
    m = 2 ** (jp + 4)
    vlo = ceildiv(2**jp * x - cp, 3**kp)
    vhi = ceildiv(2**jp * 2*x - cp, 3**kp) - 1
    vphases = {r: ((2**jp * r - cp) * pow(3**kp, -1, m)) % m for r in (4, 8, 12)}
    original = {}
    straight = {}
    counts_old, counts_core = Counter(), Counter()
    boundary_by_type = Counter()
    nodes = 0

    @lru_cache(None)
    def family(j, k):
        jfull, kfull = jp + j, kp + k
        n2, n3 = 3*jfull - 4*kfull, 3*kfull - 2*jfull
        low, high = core_bounds(x, 2*x, n2, n3)
        modulus = 2 ** (jfull + 4)
        return low, high, modulus, pow(3**kfull, -1, modulus)

    def walk(j, k, residue, old, c, word):
        nonlocal nodes
        nodes += 1
        if k < rem:
            for d in (2, 3):
                qd = 3**d
                t = ((1 - 2*old) * pow(2 ** (j+1), -1, qd)) % qd
                nr = residue + 3**k * t
                nz = old + 2**j * t
                need((2*nz - 1) % qd == 0, "tail CRT")
                nh = 2**d * ((2*nz - 1)//qd)
                walk(j+d+1, k+d, nr, nh, 2**(d+1)*c + 2**d*3**k, word + (d,))
            return
        fullword = prefix + word
        jfull, kfull = jp+j, kp+k
        cfull = 2**j * cp + 3**kp * c
        n2, n3 = fullword.count(2), fullword.count(3)
        low, high, mm, inv = family(j, k)
        period = m * 3**k
        need(period > 32 * (vhi-vlo), "one ordinary lift per original row")
        for r, phase in vphases.items():
            base = residue + 3**k * (((phase-residue)*pow(3**k, -1, m)) % m)
            v = base + period * ceildiv(vlo-base, period)
            if v <= vhi:
                y = old + 2**j * ((v-residue)//3**k)
                if y >= 4 and not (word[-1] == 2 and y % 3 == 0):
                    num = 3**kp*v + cp
                    need(num % 2**jp == 0, "original prefix integrality")
                    p = num//2**jp
                    actual, endpoint = replay(p, target)
                    need(actual == fullword and endpoint == y, "complete original guards")
                    need(x <= p < 2*x and p % 16 == r, "original band and current")
                    need(p not in original, "original canonical deduplication")
                    original[p] = (r, word[0], y, fullword)
                    counts_old[r, word[0]] += 1
                    if not low <= y <= high:
                        boundary_by_type[n2, n3] += 1
            # A distinct reconstruction starts from the common oldest interval.
            beta = ((2**jfull*r - cfull)*inv) % mm
            yy = beta + mm*ceildiv(max(4, low)-beta, mm)
            if yy <= high and not (word[-1] == 2 and yy % 3 == 0):
                num = 3**kfull*yy + cfull
                need(num % 2**jfull == 0, "straightened lift integral")
                pp = num//2**jfull
                actual, endpoint = replay(pp, target)
                need(actual == fullword and endpoint == yy, "straightened full history")
                need(x <= pp < 2*x and pp % 16 == r, "straightened true band guard")
                need(pp not in straight, "straightened canonical deduplication")
                straight[pp] = (r, word[0], yy, fullword)
                counts_core[r, word[0]] += 1

    walk(0, 0, 0, 0, 0, ())
    need(set(straight) <= set(original), "core is a subset of complete original pasts")
    need(all(straight[p] == original[p] for p in straight), "same literal histories")
    need(all(v <= 8 for v in boundary_by_type.values()), "eight boundary integers per full count family")
    need(
        all(not (17*x <= 16*p <= 31*x) for p in set(original)-set(straight)),
        "every omitted literal past lies outside the interior band",
    )
    reference = json.loads((ASSETS / "prefix_weights.json").read_text())
    expected = next(row for row in reference if row["b"] == b and row["prefix"] == list(prefix))
    need([[counts_old[r,d] for d in (2,3)] for r in (4,8,12)] == expected["weights"], "original CRT matches exact prefix matrix witness")
    return dict(
        b=b, prefix=prefix, nodes=nodes,
        original=len(original), straightened=len(straight),
        original_weights=[[counts_old[r,d] for d in (2,3)] for r in (4,8,12)],
        straightened_weights=[[counts_core[r,d] for d in (2,3)] for r in (4,8,12)],
        boundary_integers=sorted(set(original)-set(straight)),
        interval_preserved=[vlo, vhi], prefix_modulus=m,
    )


def native_control_test():
    path = ROOT / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence/assets/native_histories.json"
    data = json.loads(path.read_text())
    rows = []
    for obj in data["witnesses"]:
        b, a, p = obj["b"], obj["a"], obj["p"]
        x = 2**b
        need(17*x <= 16*a <= 31*x, "native future survives interior restriction")
        word, oldest = replay(p, kb(b))
        need(inside_core(p, word, oldest, b), "native past survives straightening")
        fw = obj["future"]["word"]
        future = forward(a, len(fw))
        need(future == (obj["future"]["endpoint"], tuple(reversed(fw))), "native actual future")
        need(sum(d+1 for d in fw) >= b+1 and sum(d+1 for d in fw[:-1]) < b+1, "future first crossing")
        need((future[0] & -future[0]) in (4,8), "future terminal depth")
        need(a != p and (a-p) % (16*3**9) == 0, "nonzero selected ell9 edge preserved")
        rows.append(dict(b=b, a=a, p=p, oldest=oldest, difference=a-p))
    return rows


def main():
    out = {"elementary": elementary_tests(), "native_controls": native_control_test(), "prefixes": []}
    for b, w in ((60, (2,3,3)), (60, (3,2,2,3)), (91, (2,2,3,3))):
        row = prefix_test(b, w)
        out["prefixes"].append(row)
        print(json.dumps(row), flush=True)
    (HERE / "straightening_result.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_checks": "passed", "words": out["elementary"]["words_checked"], "native_control_bands": [r["b"] for r in out["native_controls"]]}))


if __name__ == "__main__":
    main()

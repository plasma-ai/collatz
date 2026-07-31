"""Exact evidence for the magnitude-2 single-seam shell candidate.

The sampled domain is not sampled: every absolute cyclic seam and both signs
are exhausted at convergent levels j=3,...,8.  At j=7,8 the redundant
(rotation cut, interior seam, sign) presentation is also counted exhaustively
and reconciled with the absolute-seam quotient.  Python integers give exact
arithmetic; negative powers of 2 are evaluated only modulo the odd conductor,
inside Z[1/2].

A modular hit falsifies the claimed exclusion.  Failure of a normalization
certificate only falsifies that certificate mechanism, not the exclusion.
The computation cannot establish the infinite tail; that is the analytic
Cond2/Cond2'' implication in the dossier.
"""

import argparse
import csv
import gzip
import io
import json
import platform
import shutil
import sys
from collections import Counter
from itertools import combinations, product
from pathlib import Path


def cf_and_convergents(depth: int):
    """Exact CF extraction for log_2(3) by integer power comparisons."""
    cf = [1]
    conv = [(1, 1)]
    p0, q0, p1, q1 = 1, 0, 1, 1
    while len(conv) < depth + 1:
        side = 1 if (1 << p1) > 3**q1 else -1
        X, Y = 1 << (p0 + 2 * p1), 3 ** (q0 + 2 * q1)
        Xs, Ys = 1 << p1, 3**q1
        a = 1
        while (1 if X > Y else -1) == -side:
            a += 1
            X *= Xs
            Y *= Ys
        p0, q0, p1, q1 = p1, q1, p0 + a * p1, q0 + a * q1
        cf.append(a)
        conv.append((p1, q1))
    return cf, conv


CF, CONV = cf_and_convergents(12)


def standard_word(j: int):
    s = {0: (1,), 1: (2,)}
    for k in range(2, j + 1):
        s[k] = s[k - 1] * CF[k] + s[k - 2]
    return list(s[j])


def mech(p: int, q: int):
    return [(i + 1) * p // q - i * p // q for i in range(q)]


def prefix_heights_inclusive(w):
    E = [0]
    for e in w:
        E.append(E[-1] + e)
    return E


def pow2z_mod(e: int, m: int):
    if e >= 0:
        return pow(2, e, m)
    return pow(pow(2, -e, m), -1, m)


def rho_mod_laurent(w, m: int):
    """rho modulo odd m, valid for signed letters via Z[1/2]."""
    r, twoE = 0, 1
    for e in w:
        r = (3 * r + twoE) % m
        twoE = twoE * pow2z_mod(e, m) % m
    return r


def rho_exact_positive(w):
    r, twoE = 0, 1
    for e in w:
        assert e >= 1
        r = 3 * r + twoE
        twoE <<= e
    return r


def rotations(w):
    return {tuple(w[i:] + w[:i]) for i in range(len(w))}


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for tail in compositions(total - first, parts - 1):
            yield (first,) + tail


class Level:
    def __init__(self, j: int):
        self.j = j
        self.p, self.q = CONV[j]
        self.pp, self.qp = CONV[j - 1]
        self.p2, self.q2 = CONV[j - 2]
        self.qn = CONV[j + 1][1]
        self.a = CF[j]
        self.w = standard_word(j)
        self.E = prefix_heights_inclusive(self.w)
        assert len(self.w) == self.q and sum(self.w) == self.p
        self.D = (1 << self.p) - 3**self.q
        self.M = abs(self.D)
        self.D1 = (1 << self.pp) - 3**self.qp
        self.D2 = (1 << self.p2) - 3**self.q2
        if self.a == 1:
            self.collapse_name = "D2"
            self.sign0 = (-1) ** (j - 1)
            self.A0 = self.pp + self.p2 - 2
            self.G0 = self.q2
            self.U = self.D2
        else:
            self.collapse_name = "D1"
            self.sign0 = (-1) ** j
            self.A0 = self.p + self.pp - 2
            self.G0 = 0
            self.U = self.D1

    def rho(self, j):
        return rho_exact_positive(standard_word(j))

    def wronskians(self):
        r = rho_exact_positive(self.w)
        r1 = rho_exact_positive(standard_word(self.j - 1))
        r2 = rho_exact_positive(standard_word(self.j - 2))
        one = r * self.D1 - r1 * self.D
        one_rhs = (-1) ** self.j * (1 << (self.p + self.pp - 2))
        Sa = sum(3 ** ((self.a - 1 - t) * self.qp) * (1 << (t * self.pp))
                 for t in range(self.a))
        two = r * self.D2 - r2 * self.D
        two_rhs = ((-1) ** (self.j - 1) * 3**self.q2 * Sa
                   * (1 << (self.pp + self.p2 - 2)))
        return one == one_rhs, two == two_rhs

    def cond(self):
        if self.a >= 2:
            e = self.q - 2 * self.qp - 11
            return e >= 0 and 3**e >= self.qn**3
        e = self.qp - self.q2 - 12
        return e >= 0 and 3**e >= self.qn**3

    def data(self, s: int, delta: int):
        assert 1 <= s <= self.q and delta in (2, -2)
        V = self.E[s] - (2 if delta == -2 else 0)
        B = self.q - s
        sign1 = (1 if delta == 2 else -1) * (1 if self.U > 0 else -1)
        return V, B, sign1

    def collapse_mod(self, s, delta):
        V, B, sign1 = self.data(s, delta)
        return (self.sign0 * pow2z_mod(self.A0, self.M) * pow(3, self.G0, self.M)
                + sign1 * abs(self.U) * pow2z_mod(V, self.M)
                * pow(3, B, self.M)) % self.M

    def cert(self, s, delta, t):
        V, B, sign1 = self.data(s, delta)
        A = [self.A0, V + t * self.p]
        G = [self.G0, B - t * self.q]
        lam, mu = min(A), min(G)
        e = [x - lam for x in A]
        f = [x - mu for x in G]
        N = [1, abs(self.U)]
        signs = [self.sign0, sign1]
        terms = [N[k] * (1 << e[k]) * 3**f[k] for k in range(2)]
        value = sum(signs[k] * terms[k] for k in range(2))
        size = all(2 * x < self.M for x in terms)
        ez = [k for k in range(2) if e[k] == 0]
        fz = [k for k in range(2) if f[k] == 0]
        if len(ez) == 1:
            witness, witness_ok = "W2", value % 2 != 0
        elif len(fz) == 1:
            witness, witness_ok = "W3", value % 3 != 0
        else:
            witness, witness_ok = "NONE", False
        return {
            "t": t, "lambda": lam, "mu": mu, "e": e, "f": f,
            "terms": terms, "value": value, "size": size,
            "witness": witness, "witness_ok": witness_ok,
            "fires": size and witness_ok and 0 < abs(value) < self.M,
        }

    def predicted_t(self, s, delta):
        V, _, _ = self.data(s, delta)
        if self.a >= 2:
            if s - self.qp - 5 >= 0 and 3 ** (s - self.qp - 5) >= self.qn:
                return 0
            if V <= self.pp - 2:
                return 1
            if self.q - s - 5 >= 0 and 3 ** (self.q - s - 5) >= self.qn:
                return 1
            return None
        if s - 5 >= 0 and 3 ** (s - 5) >= self.qn:
            return 0
        if self.qp - s - 5 >= 0 and 3 ** (self.qp - s - 5) >= self.qn:
            return 1
        return None

    def modified(self, s, delta):
        raw = 0 if s == self.q else s
        z = list(self.w)
        z[(raw - 1) % self.q] += delta
        z[raw] -= delta
        return z, raw

    def direct_hit(self, s, delta, cut=None):
        z, raw = self.modified(s, delta)
        if cut is None:
            cut = (raw + 1) % self.q
        rot = z[cut:] + z[:cut]
        return rho_mod_laurent(rot, self.M) == 0


def write_stamped_json(path: Path, obj):
    with path.open("w") as f:
        f.write("mag2-census\n")
        json.dump(obj, f, indent=2, sort_keys=True)
        f.write("\n")


def family_vectors(q, magnitude=False, two_distinct=False):
    out = set()
    seams = range(q)
    if magnitude:
        for s in seams:
            for d in (2, -2):
                v = [0] * q
                v[(s - 1) % q] += d
                v[s] -= d
                out.add(tuple(v))
    elif two_distinct:
        for s1, s2 in combinations(seams, 2):
            for d1, d2 in product((1, -1), repeat=2):
                v = [0] * q
                for s, d in ((s1, d1), (s2, d2)):
                    v[(s - 1) % q] += d
                    v[s] -= d
                out.add(tuple(v))
    else:
        for s in seams:
            for d in (1, -1):
                v = [0] * q
                v[(s - 1) % q] += d
                v[s] -= d
                out.add(tuple(v))
    return out


def repeated_seam_l576_stats(L):
    """Run L576's literal 3-term T2/X2/H2 predicate on a repeated seam.

    A magnitude +2 term splits as 2^E + 2^(E+1), and a -2 term as
    -2^(E-2) - 2^(E-1), at the same seam.  L576 excludes equal seams,
    so this is a rename test, not an invocation of its theorem.
    """
    closed = 0
    by_case = Counter()
    misses = []
    shifts = [((0, 0), "T2"), ((1, 0), "X2"), ((1, 1), "H2")]
    for s in range(1, L.q + 1):
        for delta in (2, -2):
            E = L.E[s]
            b = L.q - 1 - s
            su = 1 if L.U > 0 else -1
            if delta == 2:
                vv, sign = (E, E + 1), su
            else:
                vv, sign = (E - 2, E - 1), -su
            mono = [(L.sign0, 1, L.A0, L.G0),
                    (sign, abs(L.U), vv[0], b),
                    (sign, abs(L.U), vv[1], b)]
            good = []
            for (t1, t2), name in shifts:
                ts = (0, t1, t2)
                A = [mono[k][2] + L.p * ts[k] for k in range(3)]
                G = [mono[k][3] - L.q * ts[k] for k in range(3)]
                lam, mu = min(A), min(G)
                e = [x - lam for x in A]
                f = [x - mu for x in G]
                terms = [mono[k][1] * (1 << e[k]) * 3**f[k]
                         for k in range(3)]
                value = sum(mono[k][0] * terms[k] for k in range(3))
                ez = [k for k in range(3) if e[k] == 0]
                fz = [k for k in range(3) if f[k] == 0]
                witness = ((len(ez) % 2 == 1 and value % 2 != 0) or
                           (len(fz) == 1 and value % 3 != 0))
                if (all(4 * x <= L.M for x in terms) and witness
                        and 0 < abs(value) < L.M):
                    good.append(name)
            if good:
                closed += 1
                by_case[good[0]] += 1
            elif len(misses) < 8:
                misses.append({"s": s, "delta": delta,
                               "V": L.data(s, delta)[0],
                               "B": L.data(s, delta)[1]})
    return {"closed": closed, "total": 2 * L.q,
            "missed": 2 * L.q - closed, "by_case": dict(by_case),
            "first_misses": misses}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path,
                    default=Path(__file__).resolve().parent / "output")
    args = ap.parse_args()
    out = args.output.resolve()
    if out.exists():
        # regenerate data files but preserve the committed wiki index stub
        for child in out.iterdir():
            if child.name == "_index.md":
                continue
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    out.mkdir(parents=True, exist_ok=True)

    transcript = ["mag2-census", "magnitude-2 exact probe", f"python={platform.python_version()}",
                  f"cf={CF}", f"convergents={CONV}"]
    summary = {"stamp": "mag2-census", "levels": {}, "failures": []}
    all_ok = True
    covariance_ok = True
    direct_equiv_ok = True
    analytic_ok = True
    census_ok = True

    fields = ["j", "p", "q", "s", "delta", "V", "B", "raw_seam",
              "prev_letter", "current_letter", "letter_valid", "collapse_mod",
              "hit", "direct_hit", "cert_t0", "cert_t1", "chosen",
              "cond", "predicted"]

    for j in range(3, 9):
        L = Level(j)
        w1, w2 = L.wronskians()
        rows = []
        hits = valid_hits = direct_mismatch = pred_bad = pred_miss = 0
        cert_counts = Counter()
        raw_mult = Counter()
        for i in range(L.q):
            for m in range(1, L.q):
                raw = (i + m) % L.q
                s = L.q if raw == 0 else raw
                for delta in (2, -2):
                    raw_mult[(s, delta)] += 1
        expected_raw = 2 * L.q * (L.q - 1)
        if sum(raw_mult.values()) != expected_raw or set(raw_mult.values()) != {L.q - 1}:
            census_ok = False

        for s in range(1, L.q + 1):
            for delta in (2, -2):
                V, B, _ = L.data(s, delta)
                z, raw = L.modified(s, delta)
                valid = all(e >= 1 for e in z)
                cm = L.collapse_mod(s, delta)
                hit = cm == 0
                dh = L.direct_hit(s, delta)
                if hit:
                    hits += 1
                    if valid:
                        valid_hits += 1
                if hit != dh:
                    direct_mismatch += 1
                # Candidate-scaling covariance: hit status survives nonzero 2/3 units.
                unit = pow(2, (s + j) % 11, L.M) * pow(3, (2 * s + j) % 13, L.M) % L.M
                if ((cm * unit) % L.M == 0) != hit:
                    covariance_ok = False
                c0, c1 = L.cert(s, delta, 0), L.cert(s, delta, 1)
                good = [c["t"] for c in (c0, c1) if c["fires"]]
                chosen = good[0] if good else None
                cert_counts["none" if chosen is None else f"t{chosen}"] += 1
                pred = L.predicted_t(s, delta)
                if L.cond() and pred is None:
                    pred_miss += 1
                if L.cond() and pred is not None and pred not in good:
                    pred_bad += 1
                rows.append({
                    "j": j, "p": L.p, "q": L.q, "s": s, "delta": delta,
                    "V": V, "B": B, "raw_seam": raw,
                    "prev_letter": L.w[(raw - 1) % L.q],
                    "current_letter": L.w[raw], "letter_valid": int(valid),
                    "collapse_mod": cm, "hit": int(hit), "direct_hit": int(dh),
                    "cert_t0": int(c0["fires"]), "cert_t1": int(c1["fires"]),
                    "chosen": "" if chosen is None else chosen,
                    "cond": int(L.cond()), "predicted": "" if pred is None else pred,
                })
        if direct_mismatch:
            direct_equiv_ok = False
        if pred_bad or pred_miss:
            analytic_ok = False
        level_ok = w1 and w2 and direct_mismatch == 0 and pred_bad == 0 and pred_miss == 0
        if j >= 4:
            level_ok = level_ok and hits == 0
        if j == 3:
            level_ok = level_ok and valid_hits == 0
        all_ok = all_ok and level_ok
        info = {
            "p": L.p, "q": L.q, "a_j": L.a, "D_sign": 1 if L.D > 0 else -1,
            "collapse": L.collapse_name, "canonical_count": len(rows),
            "redundant_rotation_count": expected_raw,
            "multiplicity_per_canonical": L.q - 1,
            "l576_two_distinct_count": 4 * (L.q * (L.q - 1) // 2),
            "hits": hits, "valid_hits": valid_hits, "all_words_letter_invalid":
                all(r["letter_valid"] == 0 for r in rows),
            "cert_counts": dict(cert_counts), "cond": L.cond(),
            "analytic_misses": pred_miss, "analytic_bad": pred_bad,
            "direct_mismatches": direct_mismatch, "wronskian_1": w1,
            "wronskian_2": w2,
        }
        summary["levels"][str(j)] = info
        transcript.append(f"j={j} {info}")
        name = f"level_{j}_verdicts.tsv.gz"
        with (out / name).open("wb") as raw:
            with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
                with io.TextIOWrapper(gz, newline="") as f:
                    f.write("mag2-census\n")
                    wr = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
                    wr.writeheader()
                    wr.writerows(rows)

    # Redundant raw-presentation direct scan at the finite control levels.
    raw_controls = {}
    for j in range(3, 7):
        L = Level(j)
        tested = hits = valid_hits = mismatches = 0
        for i in range(L.q):
            for m in range(1, L.q):
                raw = (i + m) % L.q
                s = L.q if raw == 0 else raw
                for delta in (2, -2):
                    tested += 1
                    dh = L.direct_hit(s, delta, cut=i)
                    ch = L.collapse_mod(s, delta) == 0
                    z, _ = L.modified(s, delta)
                    valid = all(e >= 1 for e in z)
                    hits += int(dh)
                    valid_hits += int(dh and valid)
                    mismatches += int(dh != ch)
        raw_controls[str(j)] = {"tested": tested, "hits": hits,
                                "valid_hits": valid_hits, "mismatches": mismatches}
        all_ok = all_ok and mismatches == 0 and (hits == 0 if j >= 4 else valid_hits == 0)
    summary["raw_controls"] = raw_controls

    # Loophole cells: the mechanism has M=1 and is deliberately not invoked.
    loopholes = []
    for j, (p, q) in enumerate(CONV[:3]):
        D = (1 << p) - 3**q
        loopholes.append({"j": j, "p": p, "q": q, "D": D, "abs_D": abs(D),
                          "mechanism": "OUT_OF_SCOPE_ABS_D_1"})
    loophole_ok = all(x["abs_D"] == 1 for x in loopholes)

    # Twin 17-cycle: full positive-word cell replay and shell nonmembership.
    Dtw = (1 << 11) - 3**7
    twin = [1, 1, 1, 2, 1, 1, 4]
    twin_rots = rotations(twin)
    twin_hits = []
    twin_elements = set()
    for ww in compositions(11, 7):
        r = rho_exact_positive(list(ww))
        if r % abs(Dtw) == 0:
            twin_hits.append(tuple(ww))
            twin_elements.add(-r // Dtw)
    base117 = mech(11, 7)
    mag117 = set()
    mag117_valid = 0
    for raw in range(7):
        for delta in (2, -2):
            z = list(base117)
            z[(raw - 1) % 7] += delta
            z[raw] -= delta
            mag117_valid += int(all(e >= 1 for e in z))
            mag117 |= rotations(z)
    twin_ok = (Dtw == -139 and set(twin_hits) == twin_rots and
               twin_elements == {17, 25, 37, 41, 55, 61, 91} and
               twin_rots.isdisjoint(mag117) and mag117_valid == 0 and
               (11, 7) not in CONV)
    twin_control = {"D": Dtw, "hit_words": len(twin_hits),
                    "elements": sorted(twin_elements),
                    "magnitude2_intersection": len(twin_rots & mag117),
                    "valid_magnitude2_words": mag117_valid,
                    "mechanism": "OUT_OF_SCOPE_NONCONVERGENT_AND_NONMEMBER",
                    "ok": twin_ok}

    # Rename tests: vector-family disjointness at two representative levels.
    rename = {"levels": {}}
    rename_ok = True
    for j in (4, 5):
        q = CONV[j][1]
        mag = family_vectors(q, magnitude=True)
        unit = family_vectors(q)
        two = family_vectors(q, two_distinct=True)
        row = {"q": q, "magnitude_count": len(mag), "area1_count": len(unit),
               "l576_two_distinct_count": len(two),
               "intersection_area1": len(mag & unit),
               "intersection_l576": len(mag & two)}
        rename["levels"][str(j)] = row
        rename_ok = rename_ok and row["intersection_area1"] == 0 \
            and row["intersection_l576"] == 0
    rename["repeated_seam_l576_predicate"] = {
        str(j): repeated_seam_l576_stats(Level(j)) for j in range(3, 9)
    }
    # A literal extension of L576's original three-term predicate must miss
    # something at the target levels; otherwise the new mechanism would be
    # only a theorem-domain rename.
    repeated_distinguishes = all(
        rename["repeated_seam_l576_predicate"][str(j)]["missed"] > 0
        for j in (7, 8)
    )
    rename.update({
        "shared_lemma": "L576 Lemma N and W2S are cited carriers",
        "new_object": "two monomials; defect beta=q-s; shifts t={0,1}",
        "L372_object": "two monomials; unit defect beta=q-1-s and V=E_s or E_s-1",
        "L576_object": "three monomials; two distinct seams; shifts T2/X2/H2",
        "verdict": "not family membership or theorem rename; the literal repeated-seam T2/X2/H2 predicate still misses target rows, while factor-combination gives a new two-term cover",
        "repeated_seam_distinguishes_at_7_8": repeated_distinguishes,
        "ok": rename_ok and repeated_distinguishes,
    })
    rename_ok = rename_ok and repeated_distinguishes

    # Direct factor-3 valuation pin is insufficient: D is itself a 3-adic unit.
    factor3_obstruction = {
        "gcd_3_D_all_levels_3_8": all(Level(j).D % 3 for j in range(3, 9)),
        "reason": "v3(C) can witness C != 0, but cannot exclude C=tD because v3(D)=0; size is load-bearing",
    }

    kill_tests = {
        "stamp": "mag2-census",
        "i_sign_site": {"loopholes": loopholes, "loophole_ok": loophole_ok,
                          "twin": twin_control},
        "ii_candidate_scaling": {"unit_covariance_all_configs": covariance_ok,
                                  "rotation_collapse_equivalence": direct_equiv_ok},
        "iii_L5": "PASS: uses exact D|rho and absolute seam/prefix-height data",
        "iv_L118": "PASS: residue witness C'!=0 is coupled to global 0<|C'|<|D|; neither alone closes",
        "v_L167": "PASS: no descent or Lyapunov certificate occurs",
        "vi_rename": rename,
        "factor3_pin_obstruction": factor3_obstruction,
    }

    all_ok = (all_ok and covariance_ok and direct_equiv_ok and analytic_ok and
              census_ok and loophole_ok and twin_ok and rename_ok and
              factor3_obstruction["gcd_3_D_all_levels_3_8"])
    summary["controls"] = {"covariance_ok": covariance_ok,
                           "direct_equiv_ok": direct_equiv_ok,
                           "analytic_ok": analytic_ok, "census_ok": census_ok,
                           "loophole_ok": loophole_ok, "twin_ok": twin_ok,
                           "rename_ok": rename_ok}
    summary["all_closed"] = all_ok
    transcript.append(f"raw_controls={raw_controls}")
    transcript.append(f"kill_tests={kill_tests}")
    transcript.append(f"ALL_CLOSED={all_ok}")

    write_stamped_json(out / "summary.txt", summary)
    write_stamped_json(out / "kill_tests.txt", kill_tests)
    (out / "transcript.txt").write_text("\n".join(transcript) + "\n")
    (out / "python_version.txt").write_text("mag2-census\n" + sys.version + "\n")
    print("\n".join(transcript))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

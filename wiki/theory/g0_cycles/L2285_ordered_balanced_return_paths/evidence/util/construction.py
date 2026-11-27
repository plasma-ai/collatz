"""Exact affine cylinders and common-denominator guarded path construction."""
from __future__ import annotations

from fractions import Fraction
from math import gcd
from tools import Checker

CHECKER = Checker(quiet=True)

def require(ok, message):
    CHECKER.check(message, ok)
    if not ok:
        raise ArithmeticError(message)

def affine(word, q=3, c=1):
    E = C = 0
    for a in word:
        C = q * C + c * (1 << E)
        E += a
    return E, C


def past(w, i, m):
    return tuple(w[(i-m+j) % len(w)] for j in range(m))


def future(w, i, f):
    return tuple(w[(i+j) % len(w)] for j in range(f))


def entrance(word, q=3, c=1):
    E, C = affine(word, q, c)
    M = 1 << (E + 1)
    return (((1 << E) - C) * pow(q ** len(word), -1, M)) % M, M


def joint_residue(p, f, q=3, c=1):
    """Current source, given the complete past p and complete future f."""
    r2, M2 = entrance(f, q, c)
    Ep, Cp = affine(p, q, c)
    Mq = q ** len(p)
    rq = Cp * pow(1 << Ep, -1, Mq) % Mq if Mq > 1 else 0
    z = (rq-r2) * pow(M2, -1, Mq) % Mq if Mq > 1 else 0
    return r2 + M2*z, M2*Mq


def ceil(x):
    return -((-x.numerator)//x.denominator)


def integer_in(r, modulus, lo, hi):
    n = ceil(lo)
    n += (r-n) % modulus
    return n if n < hi else None


def is_hole(x, b, a):
    return b <= x < 2*b and a == 1 and 3*x+1 >= 4*b


def literal_return(n, block, H):
    b, x = 1 << H, n
    require(is_hole(x, b, ((3*x+1) & -(3*x+1)).bit_length()-1), "integer source hole")
    for j, a in enumerate(block):
        t = 3*x+1
        require(t % (1 << a) == 0 and (t >> a) % 2 == 1, "integer path literal")
        x = t >> a
        require(1 <= x < 4*b, "integer path within actual height")
        aa = ((3*x+1) & -(3*x+1)).bit_length()-1
        require(is_hole(x, b, aa) == (j+1 == len(block)), "integer first return, no skipped hole")
    return x


BLOCKS = ((1, 2), (1, 1, 3), (1, 3, 1))

def common_cycle(w):
    E, C = affine(w)
    D = (1 << E)-3**len(w)
    if D <= 0:
        return None
    require(C > 0 and D % 2 == 1 and D % 3 != 0, "positive localized cycle")
    values, z = [], C
    for a in w:
        values.append(z)
        num = 3*z+D
        require(num % (1 << a) == 0, "exact common-denominator transport")
        z = num >> a
        require(z % 2 == 1, "exact odd endpoint and prescribed valuation")
    require(z == C, "common-denominator cycle")
    return D, values


def fast_order(w, D, xs, H, depths=range(12), keep_near=False, past_guards=False):
    """Keep the one exact common denominator; no repeated huge gcds."""
    b, K = 1 << H, len(w)
    cuts = [i for i, x in enumerate(xs)
            if w[i] == 1 and b*D <= x < 2*b*D and 3*x+D >= 4*b*D]
    if not cuts:
        return {"holes": 0}
    Jlo, Jhi = Fraction(4*b-1, 3), Fraction(2*b)
    rows = []
    for i, end in zip(cuts, cuts[1:]+[cuts[0]+K]):
        k, lo, hi = end-i, Jlo, Jhi
        A = C = 0
        for j in range(k+1):
            ix = (i+j) % K
            if j in (0, k):
                L, U = Jlo, Jhi
            else:
                upper = 1 << (xs[ix]//D).bit_length()
                L, U = Fraction(upper//2), Fraction(min(upper, 4*b))
                if w[ix] == 1 and 3*xs[ix]+D < 4*b*D:
                    U = min(U, Jlo)
            lo = max(lo, ((1 << A)*L-C)/3**j)
            hi = min(hi, ((1 << A)*U-C)/3**j)
            if j < k:
                C = 3*C+(1 << A)
                A += w[ix]
        require(lo.numerator*D <= xs[i]*lo.denominator and
                xs[i]*hi.denominator < hi.numerator*D, "full exact guard cell")
        rows.append((i, k, lo, hi))
    order = sorted(range(len(cuts)), key=lambda j: xs[cuts[j]])
    result = {"holes": len(cuts), "max_return_length": max(k for _, k, _, _ in rows),
              "primitive": len(set(xs)) == K, "nonintegral": gcd(D, xs[0]) < D,
              "ordered_pass_depths": [], "levels": []}
    require(result["primitive"] and result["nonintegral"], "primitive rational countertest")
    for m in depths:
        active_rows = []
        for i, k, lo, hi in rows:
            if past_guards:
                B = Cpast = 0
                for ell in range(1, m+1):
                    ix = (i-ell) % K
                    a = w[ix]
                    Cpast = 3**(ell-1)+(1 << a)*Cpast
                    B += a
                    upper = 1 << (xs[ix]//D).bit_length()
                    L, U = Fraction(upper//2), Fraction(min(upper, 4*b))
                    if a == 1 and b*D <= xs[ix] < 2*b*D and 3*xs[ix]+D >= 4*b*D:
                        L = max(L, Jlo)
                    elif a == 1 and 3*xs[ix]+D < 4*b*D:
                        U = min(U, Jlo)
                    lo = max(lo, (3**ell*L+Cpast)/(1 << B))
                    hi = min(hi, (3**ell*U+Cpast)/(1 << B))
                require(lo.numerator*D <= xs[i]*lo.denominator and
                        xs[i]*hi.denominator < hi.numerator*D, "all past real guards")
            active_rows.append((i, k, lo, hi))
        selected = [None]*len(cuts)
        last = 0
        failure = None
        for rank, jj in enumerate(order):
            i, k, lo, hi = active_rows[jj]
            r, mod = joint_residue(past(w, i, m), future(w, i, k+1))
            y = integer_in(r, mod, max(lo, Fraction(last+1)), hi)
            if y is None:
                failure = {"rank": rank, "cut": jj, "previous": last,
                           "residue": r, "modulus": mod,
                           "interval": [str(lo), str(hi)]}
                break
            selected[jj] = last = y
        rec = {"past_depth": m, "ordered_matching": failure is None, "failure": failure}
        if failure is None:
            result["ordered_pass_depths"].append(m)
            ends = [literal_return(y, future(w, i, k), H)
                    for (i, k, _, _), y in zip(rows, selected)]
            mismatch = [j for j, z in enumerate(ends) if z != selected[(j+1) % len(cuts)]]
            require(mismatch, "ordered matching must not be actual cycle")
            j = mismatch[0]
            rec.update({"candidates": selected, "endpoints": ends,
                        "mismatch_count": len(mismatch),
                        "first_mismatch": {"cut": j, "source": selected[j],
                                           "image": ends[j], "next_source": selected[(j+1) % len(cuts)],
                                           "return_word": future(w, rows[j][0], rows[j][1])}})
            nearest = []
            for i, k, lo, hi in active_rows:
                r, mod = joint_residue(past(w, i, m), future(w, i, k+1))
                t = (xs[i]-r*D)//(mod*D)
                possible = [r+mod*s for s in (t, t+1) if lo <= r+mod*s < hi]
                require(possible, "nearest source exists whenever the whole cell is occupied")
                nearest.append(min(possible, key=lambda y: abs(y*D-xs[i])))
            nearends = [literal_return(y, future(w, i, k), H)
                        for (i, k, _, _), y in zip(rows, nearest)]
            source_gaps = [nearest[b]-nearest[a] for a, b in zip(order, order[1:])]
            target_gaps = [nearends[(b-1) % len(rows)]-nearends[(a-1) % len(rows)]
                           for a, b in zip(order, order[1:])]
            mismatches = [j for j in range(len(rows)) if nearends[j] != nearest[(j+1) % len(rows)]]
            require(mismatches, "nearest candidates are not a literal cycle")
            j = mismatches[0]
            rec["nearest_matching"] = {
                "both_orders": min(source_gaps) > 0 and min(target_gaps) > 0,
                "minimum_source_gap": min(source_gaps), "minimum_target_gap": min(target_gaps),
                "mismatch_count": len(mismatches),
                "total_defect": sum(nearends)-sum(nearest),
                "first_mismatch": {"cut": j, "source": nearest[j], "image": nearends[j],
                                   "next_source": nearest[(j+1) % len(rows)],
                                   "return_word": future(w, rows[j][0], rows[j][1])}}
            if keep_near:
                rec["near_replay"] = {"sources": nearest, "images": nearends, "rank_order": order,
                                      "blocks": [future(w, i, k) for i, k, _, _ in rows],
                                      "intervals": [(str(lo), str(hi)) for _, _, lo, hi in active_rows]}
        result["levels"].append(rec)
        if failure is not None:
            break
    return result

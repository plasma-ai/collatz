"""Fixed-source tests: two-cut divided differences on one fixed ordinary
exponent, Aitken (second divided difference) extrapolation, and the
power-retaining switch bank.  Exact integers / rationals; 2-adic numbers are
handled modulo 2^K with explicit precision bookkeeping.  No asymptotic claim.
"""

from util.checking import need

import importlib.util
import json
import math
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BASE = ROOT / ('wiki/research/spine_potential/g2_prime_top_density_kill_l528/'
               'bounded_depth_returns')
K = 480                     # working 2-adic precision (bits)
MOD = 1 << K
L3 = math.log2(3)
PRIMES = (2**127 - 1, 2**89 - 1, 1000000007)




def v2(x):
    x = abs(x)
    need(x != 0, 'v2 of zero')
    return (x & -x).bit_length() - 1


def v3(x):
    x = abs(x)
    need(x != 0, 'v3 of zero')
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return v


def kappa(x):
    x = abs(x)
    return x >> v2(x) if x % 3 else kappa(x // 3)


def lg(x):
    return math.log2(abs(x)) if x else float('-inf')


def data(w, p=3):
    t = o = e = 0
    for d in w:
        e = p**d * e + 2 ** (t + d)
        t, o = t + d + 1, o + d
    return t, o, e


def fr2(q, k=K):
    """A 2-integral rational as a residue modulo 2^k."""
    need(q.denominator % 2 == 1, '2-integral rational')
    m = 1 << k
    return q.numerator * pow(q.denominator, -1, m) % m


@lru_cache(maxsize=None)
def power_ladder(k):
    """Exact 3^(2^i) residues, shared by all logs at one precision."""
    mask = (1 << k) - 1
    out = [3 & mask]
    for _ in range(k - 3):
        out.append((out[-1] * out[-1]) & mask)
    return tuple(out)


def dlog3(y, k=K):
    """n mod 2^(k-2) with 3^n = y mod 2^k (y = 1 or 3 mod 8)."""
    need(y % 8 in (1, 3), 'power subgroup')
    n = 0
    current = 1
    mask = (1 << k) - 1
    ladder = power_ladder(k)
    for i in range(k - 2):
        m = 1 << (i + 3)
        if current % m != y % m:
            n += 1 << i
            current = (current * ladder[i]) & mask
    need(pow(3, n, 1 << k) == y % (1 << k), 'log exact')
    return n


def v2res(x, k):
    """Valuation of a residue modulo 2^k, or k if zero (meaning >= k)."""
    x %= 1 << k
    return k if x == 0 else v2(x)


# u-coordinate inverse branches: u=1+22z/7, Phi_d(u)=alpha_d u+beta_d
ALPHA = {2: F(8, 9), 3: F(16, 27)}
BETA = {2: F(-9, 7), 3: F(-11, 21)}
# y=22z+7 centres: y+81 multiplies by 9/8 (d=2), y+9 by 27/16 (d=3)
CENTRE = {2: 81, 3: 9}


def phi(w, u=F(1)):
    for d in reversed(w):
        u = ALPHA[d] * u + BETA[d]
    return u


def zres(N, k):
    m = 1 << (k + 1)
    return ((pow(3, N, m) - 1) // 2 * 7 * pow(11, -1, 1 << k)) % (1 << k)


def word_from_res(z, prec, p=3):
    """Literal departures readable from z mod 2^prec.  Returns accepted blocks
    with the residue (and remaining precision) after each, plus the exit depth."""
    w, ys = [], []
    while True:
        vz = v2res(z, prec)
        need(vz < prec, 'enough precision to read the next depth')
        if vz not in (2, 3):
            return w, ys, vz
        d = vz
        need(prec >= d + 1 + 6, 'precision margin')
        z = ((p**d * z + 2**d) >> (d + 1)) % (1 << (prec - d - 1))
        prec -= d + 1
        w.append(d)
        ys.append((z, prec))


def runs(w):
    out = []
    for d in w:
        if out and out[-1][0] == d:
            out[-1][1] += 1
        else:
            out.append([d, 1])
    return out


def switch_bank(w, lead):
    """Terms of 2^T (Y_end + c_last) = lead*3^O + c_1*3^O + sum (c_{r+1}-c_r)2^T_r 3^(O-O_r).
    `lead` is the coefficient attached to 3^O (for Z_N it is 7*3^N, given symbolically
    as a callable modulo m).  Returns (coefficients, (T_r, O-O_r) exponents)."""
    T, O, _ = data(w)
    rr = runs(w)
    terms = [('c1', CENTRE[rr[0][0]], 0, O)]
    t = o = 0
    for i, (d, n) in enumerate(rr[:-1]):
        t += (d + 1) * n
        o += d * n
        nxt = rr[i + 1][0]
        terms.append(('sw', CENTRE[nxt] - CENTRE[d], t, O - o))
    return T, O, terms, CENTRE[rr[-1][0]]


def sum_switch_terms(terms):
    """Evaluate the identical ordered bank by Horner's rule in three.

    The list retains every original signed coefficient and dyadic power.
    """
    _, c, t, last_o = terms[0]
    result = c * 2**t
    for _, c, t, o in terms[1:]:
        need(last_o >= o, 'ordered bank Horner exponent')
        result = result * 3**(last_o - o) + c * 2**t
        last_o = o
    return result * 3**last_o


def cut_table(N, w, lead_res, label, nonpower=False):
    """Cut-by-cut exponent-coordinate quantities for one fixed source.
    lead_res = 3^N (or U) modulo 2^K."""
    rows = []
    nus = []
    cs = []
    Nexp = None if nonpower else N
    logsrc = dlog3(lead_res)            # = N mod 2^(K-2) for a power
    if not nonpower:
        need(logsrc == N % (1 << (K - 2)), 'log of the power is the ordinary N')
    for j in range(1, len(w) + 1):
        pre = tuple(w[:j])
        T, O, E = data(pre)
        c = phi(pre)
        num, den = c.numerator, c.denominator
        need(kappa(den) in (1, 7) and den % 2, 'cut centre denominator is 7*3^O up to sign')
        cres = fr2(c)
        prec_u = v2res(lead_res - cres, K)          # v2(3^N - c_w)
        nu = dlog3(cres)
        prec_e = v2res(logsrc - nu, K - 2)          # v2(N - nu_w)
        need(prec_e == prec_u - 2, 'exponent precision = u precision - 2')
        need(prec_u >= T + 1, 'cylinder: 3^N = c_w mod 2^(T+1)')
        h = max(lg(num), lg(den))
        charge = lg(kappa(num)) + lg(kappa(den))
        rows.append(dict(
            cut=j, T=T, O=O, word=''.join(map(str, pre)),
            prec_u=prec_u, prec_exp=prec_e,
            height_bits=round(h, 3),
            kappa_num_bits=round(lg(kappa(num)), 3),
            kappa_den_bits=round(lg(kappa(den)), 3),
            two_term_charge=round(charge, 3),
            saving=round(prec_u - charge, 3),
            expansion_bits=round(O * L3 - T, 3),
            deficit_minus_expansion=round(charge - prec_u - (O * L3 - T), 3),
        ))
        nus.append(nu)
        cs.append(c)
    # first divided differences: N-free word data
    dd = []
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            ratio = cs[j] / cs[i]
            nd = dlog3(fr2(ratio))
            need((nus[j] - nus[i] - nd) % (1 << (K - 2)) == 0,
                 'divided difference equals log of word-data ratio')
            # return identity: c_j = c_i + (2^T_i/3^O_i)(Phi_{w'}(1) - 1)
            Ti, Oi, _ = data(tuple(w[:i + 1]))
            wp = tuple(w[i + 1:j + 1])
            need(cs[j] == cs[i] + F(2**Ti, 3**Oi) * (phi(wp) - 1),
                 'divided difference is the return identity')
            dd.append(dict(i=i + 1, j=j + 1, v2_diff=v2res(nus[j] - nus[i], K - 2)))
    # second divided differences (Aitken) in u and in exponent coordinates
    ait = []
    best = None
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            for k in range(j + 1, len(cs)):
                a, b, c = cs[i], cs[j], cs[k]
                den = (c - b) - (b - a)
                if den == 0:
                    continue
                cstar = c - (c - b) ** 2 / den
                if cstar.denominator % 2 == 0 or cstar == 0:
                    pu = None
                else:
                    pu = v2res(lead_res - fr2(cstar), K)
                bi, bj = tuple(w[i + 1:j + 1]), tuple(w[j + 1:k + 1])
                periodic = bi == bj
                if periodic:
                    U = tuple(w[:i + 1])
                    Tv, Ov, _ = data(bi)
                    fix = (BETA_FIX(bi))
                    need(cstar == phi(U, fix), 'Aitken on equal blocks = periodic centre')
                ch = (lg(kappa(cstar.numerator)) + lg(kappa(cstar.denominator))
                      if pu is not None else None)
                # exponent-coordinate Aitken
                x, y, zz = nus[i], nus[j], nus[k]
                dx, dy = (y - x) % (1 << (K - 2)), (zz - y) % (1 << (K - 2))
                dd2 = (dy - dx) % (1 << (K - 2))
                pe = None
                if dd2:
                    s = v2(dd2)
                    if 2 * v2(dy) - s >= 0 and s < K - 40:
                        mm = 1 << (K - 2 - s)
                        corr = ((dy * dy) >> s) * pow(dd2 >> s, -1, mm) % mm
                        nstar = (zz - corr) % mm
                        pe = v2res(logsrc - nstar, K - 2 - s)
                row = dict(i=i + 1, j=j + 1, k=k + 1, periodic=periodic,
                           prec_u=pu, charge=None if ch is None else round(ch, 3),
                           saving=None if ch is None else round(pu - ch, 3),
                           prec_exp_aitken=pe, prec_exp_last=v2res(logsrc - zz, K - 2))
                ait.append(row)
                if row['saving'] is not None and (best is None or row['saving'] > best['saving']):
                    best = row
    return dict(label=label, N=Nexp, cuts=rows, first_dd_pairs=len(dd),
                aitken_triples=len(ait),
                aitken_best=best,
                aitken_periodic=[r for r in ait if r['periodic']],
                exp_aitken_gain=max(((r['prec_exp_aitken'] or 0) - r['prec_exp_last'])
                                    for r in ait) if ait else None)


def BETA_FIX(v):
    """Fixed point of the affine map Phi_v (periodic centre in u)."""
    T, O, _ = data(v)
    a = F(2**T, 3**O)
    b = phi(v, F(0))
    return b / (1 - a)


def bank_check(w, lead_mod, label, extra=None):
    """Verify the switch-bank identity modulo 2^K and modulo large primes, with
    Y_end computed by the literal orbit modulo each modulus."""
    T, O, terms, clast = switch_bank(w, None)
    out = dict(label=label, T=T, O=O, runs=len(runs(w)), terms=len(terms) + 1)
    for name, m, lead in lead_mod:
        # orbit of y0 = 7*lead modulo m (m odd prime) using exact divisions
        if name == '2adic':
            continue
        y = 7 * lead % m
        for d in w:
            if d == 2:
                y = 9 * (y + 9) * pow(8, -1, m) % m
            else:
                y = 9 * (3 * y + 11) * pow(16, -1, m) % m
        lhs = pow(2, T, m) * (y + clast) % m
        rhs = 7 * lead * pow(3, O, m) % m
        for _, coef, t, o in terms:
            rhs = (rhs + coef * pow(2, t, m) * pow(3, o, m)) % m
        need(lhs == rhs, f'switch bank identity modulo prime ({label})')
    # 2-adic valuation of the bank: T + v2(Y_end + c_last)
    return out


def main():
    res = {}
    # ---- Stress instance: N=1215047510 -------------------------------------
    N = 1215047510
    z = zres(N, K)
    w, ys, exitd = word_from_res(z, K)
    T, O, _ = data(w)
    res['stress_word'] = dict(N=N, departure=''.join(map(str, w)), T=T,
                              accepted=''.join(map(str, w[:-1])), T_accepted=data(w[:-1])[0],
                              exit_depth=exitd, bits_N=N.bit_length())
    p3N = pow(3, N, MOD)
    tab = cut_table(N, w, p3N, 'N=1215047510')
    res['stress'] = tab
    # bank: modular checks, kappa charge, precision
    leads = [('p', p, pow(3, N, p)) for p in PRIMES]
    bank = bank_check(w, leads, 'N=1215047510')
    Tw, Ow, terms, clast = switch_bank(w, None)
    yend, prec = ys[-1]
    y_end_res = (22 * yend + 7) % (1 << prec)
    bank['precision'] = Tw + v2res(y_end_res + clast, prec)
    bank['kappa_charge_bits'] = round(lg(7) + sum(lg(kappa(c)) for _, c, _, _ in terms), 3)
    bank['log2_height'] = round((N + Ow) * L3 + lg(7), 1)
    # 2-adic identity check of the bank at precision K
    rhs = 7 * pow(3, N + Ow, MOD)
    for _, coef, t, o in terms:
        rhs += coef * pow(2, t, MOD) * pow(3, o, MOD)
    need(v2res(rhs, K) == bank['precision'], 'bank 2-adic valuation is T+v2(Y_end+c)')
    res['stress_bank'] = bank
    # the zero-lift segment, cut by cut
    seg = [r for r in tab['cuts'] if 29 <= r['T'] <= 39]
    res['stress_segment'] = seg

    # ---- Original Z fixtures -----------------------------------------------
    fx = []
    for a, wexp in ((40806, (3, 2, 3, 2)), (1778076, (2, 2, 3, 2, 2, 3, 2))):
        Nf = 3 * a + 2
        zf = zres(Nf, K)
        wf, ysf, ex = word_from_res(zf, K)
        need(tuple(wf[:-1]) == wexp, 'fixture accepted word (departure adds the exit block)')
        tb = cut_table(Nf, wf, pow(3, Nf, MOD), f'a={a}')
        # exact bank with full integers
        Tf, Of, termsf, cl = switch_bank(wf, None)
        P = pow(3, Nf)
        y = 7 * P
        for d in wf:
            y = 9 * (y + 9) // 8 if d == 2 else 9 * (3 * y + 11) // 16
        lhs = 2**Tf * (y + cl)
        rhs = 7 * P * 3**Of + sum(c * 2**t * 3**o for _, c, t, o in termsf)
        need(sum_switch_terms(termsf) == rhs - 7 * P * 3**Of,
             'Horner and direct bank agree on the literal power fixture')
        need(lhs == rhs, 'exact switch bank at fixture')
        fx.append(dict(table=tb, bank=dict(
            terms=len(termsf) + 1, precision=v2(lhs),
            kappa_charge_bits=round(lg(7), 3),
            two_term_charge_last=tb['cuts'][-1]['two_term_charge'],
            log2_height=round(lg(rhs), 1), T=Tf)))
    res['z_fixtures'] = fx

    # ---- Nonpowers ----------------------------------------------------------
    nps = []
    for label in ('weak_fake', 'strong_fake'):
        row = json.loads((BASE / f'terminal_bank/evidence/assets/{label}.json').read_text())
        U = int(row['U_hex'], 16)
        Z = 7 * (U - 1) // 22
        need(22 * Z == 7 * (U - 1), 'nonpower source integral')
        wn = [int(c) for c in row['word']]
        # exact orbit in y = 7U and exact bank, power term replaced by 7U
        Tn, On, termsn, cl = switch_bank(wn, None)
        y = 7 * U
        for d in wn:
            q, r = divmod(9 * (y + 9), 8) if d == 2 else divmod(9 * (3 * y + 11), 16)
            need(r == 0, 'nonpower literal block')
            y = q
        lhs = 2**Tn * (y + cl)
        rhs = 7 * U * 3**On + sum_switch_terms(termsn)
        need(lhs == rhs, 'exact switch bank at nonpower')
        kU = lg(kappa(U))
        # divided differences on its first 40 cuts are the same word data
        tb = cut_table(None, wn[:40], U % MOD, label, nonpower=True)
        nps.append(dict(label=label, T=Tn, runs=len(runs(wn)), terms=len(termsn) + 1,
                        precision=v2(lhs), kappa_charge_bits=round(lg(7) + kU, 1),
                        log2_U=round(lg(U), 1), v3_U=v3(U),
                        first40_cut_saving_max=max(r['saving'] for r in tb['cuts']),
                        first40_expansion_last=tb['cuts'][-1]['expansion_bits']))
    res['nonpowers'] = nps

    # ---- Periodic fixtures --------------------------------------------------
    spec = importlib.util.spec_from_file_location(
        'cuts', BASE / 'power_separation/joint_residue_transfer/evidence/util/cuts.py')
    cu = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cu)
    per = []
    for u, n, C in (((2, 3), 58, 68), ((2, 3), 59, 76), ((2, 2, 3), 151, 268),
                    ((2, 2, 3), 149, 352), ((2, 2, 3), 213, 940),
                    ((2, 3, 3), 33, 2512), ((2, 3, 3), 37, 2044)):
        rec, end = cu.periodic_fixture(u, n, C)
        Q, Eu, o, t = rec['Q'], rec['E_u'], rec['o'], rec['t']
        wq = [int(c) for c in rec['future_word']]
        need(end == (C * 3**(o * n) - Eu) // Q, 'periodic endpoint')
        y0 = 22 * end + 7
        row = dict(period=rec['period'], n=n, C=C, t=t, o=o, future=rec['future_word'])
        if wq:
            Tq, Oq, termsq, cl = switch_bank(wq, None)
            y = y0
            for d in wq:
                y = 9 * (y + 9) // 8 if d == 2 else 9 * (3 * y + 11) // 16
            c1 = CENTRE[wq[0]]
            K0 = (7 + c1) * Q - 22 * Eu
            lhs = Q * 2**Tq * (y + cl)
            rhs = (22 * C * 3**(o * n + Oq) + K0 * 3**Oq
                   + sum(Q * c * 2**tt * 3**oo for _, c, tt, oo in termsq[1:]))
            need(lhs == rhs, 'periodic switch bank')
            row.update(T=Tq, terms=len(termsq) + 1, precision=v2(lhs),
                       kappa_22C=round(lg(kappa(22 * C)), 2),
                       kappa_K0=round(lg(kappa(K0)), 2),
                       kappa_Q=round(lg(kappa(Q)), 2),
                       log2_height=round(lg(rhs), 1))
            # exponent-coordinate cut centres e_w for 3^(on): divided differences N-free
            ens = []
            for j in range(1, len(wq) + 1):
                cw = phi(tuple(wq[:j]))
                ew = (7 * Q * cw - 7 * Q + 22 * Eu) / (22 * C)
                if ew.denominator % 2 == 0:
                    ens.append(dict(cut=j, note='coefficient 2-power exceeds precision'))
                    continue
                pu = v2res(pow(3, o * n, MOD) - fr2(ew), K)
                ens.append(dict(cut=j, prec=pu,
                                charge=round(lg(kappa(ew.numerator)) + lg(kappa(ew.denominator)), 2)))
            row['cut_centres'] = ens
        else:
            v = cu.v2(end)
            row.update(T=0, terms=1, endpoint_guard=v,
                       note='empty accepted future: no cut and no bank beyond the guard')
        per.append(row)
    res['periodic'] = per

    # ---- Controls -----------------------------------------------------------
    # 3x-1: u=2z+1=3^N, Phi^-_d(u)=(2^(d+1)/3^d)u+1, centre u*=9 for d=2; N=2 is z=4.
    ctl = []
    for r in (1, 2, 5, 20):
        c = F(1)
        for _ in range(r):
            c = F(8, 9) * c + 1
        prec = v2res(9 - fr2(c), K)
        Tm = 3 * r
        ctl.append(dict(r=r, T=Tm, prec_u=prec, num_bits=round(lg(c.numerator), 2),
                        kappa_num_bits=round(lg(kappa(c.numerator)), 2)))
        # bank: 2^T(u_end - 9) = 3^(N+O) - 9*3^O = 0 identically at N=2
    res['negative_control'] = dict(
        cuts=ctl, bank='3^(2+O)-9*3^O=0: the power and centre terms form a vanishing '
        'subsum, so the nondegenerate separation hypothesis fails exactly here')
    # literal 5x+1 prefix: same telescoping in z with centres -4/17 and -8/109
    z0 = 14743768
    wq = (3, 3, 2, 2, 2, 3)
    cen5 = {2: F(-4, 17), 3: F(-8, 109)}
    z = F(z0)
    for d in wq:
        z = (5**d * z + 2**d) / 2 ** (d + 1)
    T5, O5, _ = data(wq, 5)
    rr = runs(wq)
    rhs = 5**O5 * (z0 - cen5[rr[0][0]])
    t = o = 0
    for i, (d, n) in enumerate(rr[:-1]):
        t += (d + 1) * n
        o += d * n
        rhs += (cen5[d] - cen5[rr[i + 1][0]]) * 2**t * 5**(O5 - o)
    need(2**T5 * (z - cen5[rr[-1][0]]) == rhs, 'quinary bank identity')
    need(z == 214550063188, 'quinary endpoint')
    res['quinary_control'] = dict(
        word='332223', T=T5, O=O5, expansion_bits_per_T=round((O5 * math.log2(5) - T5) / T5, 3),
        source_kappa_bits=round(lg(z0 - 0), 1),
        note='same telescoped bank; the literal source is not a power, so its lead '
        'coefficient carries the full source height')
    return res

"""First test of the joint multi-cut instrument (exact integers only).

For a fixed integer U (a true power 3^k or a retained non-power witness) and the
actual P5 future of Z=7(U-1)/22, every prefix (cut) j gives
    22*2^T_j*y_j - D_j = 7*3^O_j*U,   D_j = 22*E_j - 7*3^O_j.        (P_j)
Cut vector v_j = (22*2^T_j*y_j, -D_j, -7*3^O_j) is orthogonal to n=(1,1,U).
Integral basis of n^perp: e1=(1,-1,0), e2=(U,0,-1).  Claim: v_j = D_j e1 + 7*3^O_j e2.
Two-cut determinant v_i x v_j = mu_ij * n with mu_ij = -154*3^O_i*2^T_i*E_ij,
and v_j - 3^(O_j-O_i) v_i = 22*2^T_i*E_ij * e1   (return identity).
Periodic-past families use (Q, C, E_u) in place of (22, 7, 7): see periodic().
"""

import json
import math
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / "pyproject.toml").is_file() and (p / "wiki").is_dir())
ASSETS = (ROOT / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/'
          'bounded_depth_returns/terminal_bank/evidence/assets')


def req(ok, why):
    if not ok:
        raise SystemExit('FAIL: ' + why)


def v2(n):
    n = abs(n)
    req(n != 0, 'v2 of zero')
    return (n & -n).bit_length() - 1


def v3(n):
    """Exact 3-adic valuation by doubling powers (fast for huge powers of three)."""
    n = abs(n)
    req(n != 0, 'v3 of zero')
    pows = [3]
    while pows[-1] ** 2 <= n and n % (pows[-1] ** 2) == 0:
        pows.append(pows[-1] ** 2)
    v = 0
    for i in range(len(pows) - 1, -1, -1):
        if n % pows[i] == 0:
            n //= pows[i]
            v += 1 << i
    req(n % 3 != 0, 'v3 complete')
    return v


def bits(n):
    return abs(n).bit_length()


def future(z):
    """Actual P5 future: list of (d, y_after) for complete blocks staying in D."""
    out = []
    while True:
        d = v2(z)
        req(d in (2, 3), 'departure in D')
        zn, r = divmod(3**d * z + 2**d, 2 ** (d + 1))
        req(r == 0, 'integral block')
        if v2(zn) not in (2, 3):
            return out, zn
        out.append((d, zn))
        z = zn


def cuts(z0, lin, const, unit_coef, keep=None):
    """Stream cut data along the actual future of z0.

    Identity checked at each cut: lin*2^T*y - D = unit_coef*3^O*P, where
    lin*z0 = unit_coef*P - const (so D_0 = -const) and D = lin*E - const*3^O.
    Yields dicts with index j and T,O,E,y,D,p3 (all cuts, or those in keep).
    """
    T = O = E = 0
    p3 = 1
    z = z0
    j = 0
    while True:
        row = dict(j=j, T=T, O=O, E=E, y=z, p3=p3, D=lin * E - const * p3)
        if keep is None or j in keep:
            yield row
        d = v2(z)
        req(d in (2, 3), 'departure in D')
        zn, r = divmod(3**d * z + 2**d, 2 ** (d + 1))
        req(r == 0, 'integral block')
        if v2(zn) not in (2, 3):
            return
        E = 3**d * E + (1 << (T + d))
        T += d + 1
        O += d
        p3 *= 3**d
        z = zn
        j += 1


def word_of(z0):
    w = []
    z = z0
    while True:
        d = v2(z)
        zn = (3**d * z + 2**d) // 2 ** (d + 1)
        if v2(zn) not in (2, 3):
            return w
        w.append(d)
        z = zn


def check_pairs(rowpairs, P, lin, unit_coef, label, vp3=None):
    """Verify the collapse identities and charge every coefficient."""
    out = []
    VP3 = v3(P) if vp3 is None else vp3
    for (a, b) in rowpairs:
        i, j = a['j'], b['j']
        # (P) at both cuts
        for r in (a, b):
            req(lin * (1 << r['T']) * r['y'] - r['D'] == unit_coef * r['p3'] * P,
                f'{label}: cut identity')
        # sub-word carry E_ij from the return identity 2^(Tj-Ti) y_j = 3^(Oj-Oi) y_i + E_ij
        dT, dO = b['T'] - a['T'], b['O'] - a['O']
        Eij = (1 << dT) * b['y'] - 3**dO * a['y']
        req(b['E'] == 3**dO * a['E'] + (1 << a['T']) * Eij, f'{label}: carry split')
        # power-free combination = return identity times e1
        comb0 = lin * (1 << b['T']) * b['y'] - 3**dO * lin * (1 << a['T']) * a['y']
        comb1 = -b['D'] + 3**dO * a['D']
        comb2 = -unit_coef * b['p3'] + 3**dO * unit_coef * a['p3']
        w = lin * (1 << a['T']) * Eij
        req((comb0, comb1, comb2) == (w, -w, 0), f'{label}: elimination = return identity')
        # determinant (cross product) = mu * (1,1,P)
        vi = (lin * (1 << a['T']) * a['y'], -a['D'], -unit_coef * a['p3'])
        vj = (lin * (1 << b['T']) * b['y'], -b['D'], -unit_coef * b['p3'])
        c = (vi[1] * vj[2] - vi[2] * vj[1],
             vi[2] * vj[0] - vi[0] * vj[2],
             vi[0] * vj[1] - vi[1] * vj[0])
        mu = -unit_coef * lin * a['p3'] * (1 << a['T']) * Eij
        req(c == (mu, mu, mu * P), f'{label}: cross product = mu*(1,1,P)')
        # Basis coordinates
        req(vi[0] == a['D'] * 1 + unit_coef * a['p3'] * P and vi[1] == -a['D'],
            f'{label}: v_i = D_i e1 + c 3^O_i e2')
        out.append(dict(
            pair=(i, j), Ti=a['T'], Tj=b['T'], Oi=a['O'], Oj=b['O'],
            bits_Eij=bits(Eij), v3_Eij=v3(Eij) if Eij else None,
            bits_return_vec=bits(w), bits_mu=bits(mu),
            bits_power_vec_min=bits(unit_coef * a['p3'] * P),
            v3_c3=v3(mu) + VP3, v3_P=VP3,
            precision_j=b['T'] + 1 + v2(b['y']),
            bits_Di=bits(a['D']), bits_Dj=bits(b['D']),
        ))
    return out


def summarize(label, P, first, last, out, extra=None, vp3=None):
    m = last['j']
    rec = dict(label=label, blocks=m, T=last['T'], O=last['O'],
               bits_P=bits(P), v3_P=v3(P) if vp3 is None else vp3, bits_Z=bits(first['y']))
    if extra:
        rec.update(extra)
    if out:
        # report first/last pairs and extremal charges
        rec['pairs_checked'] = len(out)
        rec['first_pair'] = out[0]
        rec['last_pair'] = out[-1]
        rec['max_gap_bits_return_minus_precision'] = max(
            o['bits_return_vec'] - o['precision_j'] for o in out)
        rec['min_gap_bits_return_minus_precision'] = min(
            o['bits_return_vec'] - o['precision_j'] for o in out)
        rec['all_v3_c3_eq_v3P_plus_Oi'] = all(
            o['v3_c3'] == o['v3_P'] + o['Oi'] for o in out)
        rec['all_v3_Eij_zero'] = all(o['v3_Eij'] == 0 for o in out)
    print(json.dumps(rec), flush=True)
    return rec


def run_instrument(z0, lin, const, unit_coef, P, label, sample=None, extra=None, vp3=None):
    """Check all consecutive pairs (or a sample), plus (0,m) and (1,m)."""
    m = len(word_of(z0))
    keep_far = {0, 1, m}
    far = {}
    prs = []
    prev = None
    def gen():
        nonlocal prev
        for row in cuts(z0, lin, const, unit_coef):
            if row['j'] in keep_far:
                far[row['j']] = row
            if prev is not None and (sample is None or prev['j'] % sample == 0 or row['j'] == m):
                yield (prev, row)
            prev = row
    out = check_pairs(gen(), P, lin, unit_coef, label, vp3)
    tail = []
    if m >= 1:
        tail.append((far[0], far[m]))
    if m >= 2:
        tail.append((far[1], far[m]))
    out += check_pairs(tail, P, lin, unit_coef, label, vp3)
    return summarize(label, P, far[0], far[m], out, extra, vp3), out, m


def family_Z(U, label, sample=None, vp3=None):
    z, r = divmod(7 * (U - 1), 22)
    req(r == 0, 'Z integral')
    w = ''.join(map(str, word_of(z)))
    rec, out, m = run_instrument(z, 22, 7, 7, U, label, sample=sample, vp3=vp3,
                                 extra=dict(word=w if len(w) < 40 else w[:40] + '...'))
    return rec


def kb(z):
    b = z.bit_length() - 1
    k, p = 0, 1
    while p <= 1 << (b + 1):
        k, p = k + 1, p * 3
    return k


def greedy_past(z):
    """Maximal past by the greedy inverse (depth three first); returns (odd count, root, word)."""
    odd, word = 0, []
    while True:
        moved = False
        for d in (3, 2):
            num = 2**d * (2 * z - 1)
            if num % 3**d == 0 and num // 3**d >= 4:
                z = num // 3**d
                odd += d
                word.append(d)
                moved = True
                break
        if not moved:
            return odd, z, word[::-1]


def word_data(u):
    t = o = e = 0
    for d in u:
        e = 3**d * e + (1 << (t + d))
        t += d + 1
        o += d
    return t, o, e


def periodic_fixture(u, n, C):
    t, o, Eu = word_data(u)
    Q = 3**o - 2**t
    root, r1 = divmod(C * 2 ** (n * t) - Eu, Q)
    end, r2 = divmod(C * 3 ** (n * o) - Eu, Q)
    if r1 or r2 or root < 4:
        return None
    # literal blocks u^n
    y = root
    for d in list(u) * n:
        if v2(y) != d:
            return None
        y = (3**d * y + 2**d) // 2 ** (d + 1)
    if y != end or v2(end) not in (2, 3):
        return None
    odd, groot, gword = greedy_past(end)
    if groot != root or odd != n * o or gword != list(u) * n:
        return None
    # boundary class at end; the maximizing predecessor is the first greedy inverse
    dpred = u[-1]
    pred = 2**dpred * (2 * end - 1) // 3**dpred
    s = odd - kb(end)
    kappa = kb(end) - kb(pred)
    delta = (end.bit_length() - 1) - (pred.bit_length() - 1)
    e = v2(end)
    if not ((0 <= kappa <= delta <= 1) and (0 <= s < dpred - kappa)):
        return None
    w = word_of(end)
    T = sum(d + 1 for d in w)
    rec = dict(period=''.join(map(str, u)), n=n, C=C, Q=Q, t=t, o=o, E_u=Eu,
               slope_t_over_o=f'{t}/{o}', root_bits=root.bit_length(),
               end_bits=end.bit_length(), root_mod3=root % 3,
               past_odd=odd, s=s, d=dpred, kappa=kappa, delta=delta, e=e,
               future_word=''.join(map(str, w)), future_time=T,
               full_hit_needs_future_at_least=end.bit_length(),
               slope2_root_needs_endpoint_future_below=2 * root.bit_length() - n * t)
    return rec, end


def periodic_instrument(rec, end):
    P = 3 ** (rec['n'] * rec['o'])
    summ, out, m = run_instrument(end, rec['Q'], rec['E_u'], rec['C'], P,
                                  f"periodic {rec['period']} n={rec['n']} C={rec['C']}",
                                  vp3=rec['n'] * rec['o'])
    rec['future_cuts_beyond_endpoint'] = m
    rec['pairs_checked'] = len(out)
    if out:
        rec['max_gap_bits_return_minus_precision'] = max(
            o['bits_return_vec'] - o['precision_j'] for o in out)
        rec['all_v3_c3_eq_v3P_plus_Oi'] = all(o['v3_c3'] == o['v3_P'] + o['Oi'] for o in out)
    print(json.dumps(rec), flush=True)
    return rec


def periodic():
    result = []
    fixtures = (((2, 3), 58, 68), ((2, 3), 59, 76),
                ((2, 2, 3), 151, 268), ((2, 2, 3), 149, 352),
                ((2, 3, 3), 33, 2512), ((2, 3, 3), 37, 2044))
    for u, n, coefficient in fixtures:
        got = periodic_fixture(u, n, coefficient)
        req(got is not None, 'literal first-boundary periodic witness')
        result.append(periodic_instrument(*got))
    return result


def past_and_future_cuts():
    """Root-level instrument for Z_a: past cuts 3^a 2 and future cuts share W=16^a."""
    a = 40806
    W = 16**a
    R, r = divmod(28 * W - 8, 11)
    req(r == 0, 'root integral')
    w = word_of(R)
    req(w[:a] == [3] * a and w[a] == 2, 'root history 3^a 2')
    m = len(w)
    keep = {0, 1, a // 2, a - 1, a, a + 1, m}
    rows = {row['j']: row for row in cuts(R, 11, 8, 28, keep=keep)}
    for j in (1, a // 2, a - 1, a):
        req(rows[j]['D'] == -8 * 16**j, 'past D = -E_u 2^(jt)')
    req(rows[a + 1]['D'] == 16**a * (11 * 4 - 9 * 8), 'endpoint-family D after the 2-block')
    pairs = [(0, 1), (1, a // 2), (a // 2, a), (a - 1, a), (a, a + 1), (a + 1, m), (0, m)]
    out = check_pairs([(rows[i], rows[j]) for i, j in pairs], W, 11, 28, 'root', vp3=0)
    print(json.dumps(dict(label='root-level a=40806, P=16^a', blocks=m,
                          past_D_equals_minus8_16j=True,
                          pairs=[dict(pair=o['pair'], bits_return_vec=o['bits_return_vec'],
                                      precision=o['precision_j'], bits_power_vec=o['bits_power_vec_min'],
                                      v3_c3=o['v3_c3'], Oi=o['Oi']) for o in out])),
          flush=True)

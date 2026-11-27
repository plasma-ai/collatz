"""Exact finite test of a source-dependent B=2 coupling rule.

Rule (residual-first coupling).  Fix cuts 0<p<j, a common denominator L and a
source numerator u0 (q0=u0/L).  The source fixes the link-1 class
    t1 = L*R1 - 3^s1*u0   (R1 = 2^n1 m_p - 3^s1 M, the actual link toll),
and a residual sigma1 = t1 + 2^n1*u1 is chosen among numbers +-2^al 3^be c
(c<=cmax, prime to 6) in that class with |u1|<=U.  The intermediate numerator u1
then *moves the link-2 class*:
    t2(u1) = L*R2 - 3^s2*u1,   sigma2 = t2 + 2^n2*u2.
Chronological rule: pick sigma1 minimizing the link-1 partial price
(M+1)H(q0)H(q1)out(sigma1), then the best sigma2.  Coupled rule: pick the
pair minimizing the complete W_star.  Every price is recomputed exactly with
the corpus relation() (full gcd, every center height, both residuals).
"""
from fractions import Fraction as F
from pathlib import Path
import json, math, sys
from checks import ROOT, OUT, require
U = ROOT / ('wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/'
            'two_place/endpoint_directions/word_returns/primitive_joint/center_chains/evidence/util')
sys.path.insert(0, str(U))
from chain_checks import WORDS, history, out, relation, height  # noqa: E402


def v2(n):
    return (n & -n).bit_length() - 1


def candidates(t, n, U, cmax):
    """All sigma=+-2^al*3^be*c, c<=cmax prime to 6, sigma==t mod 2^n, |sigma-t|<=2^n*U, sigma!=0."""
    W = U << n
    mod = 1 << n
    res = []
    if t % mod:
        alphas = [v2(t)]
    else:
        alphas = list(range(n, n + (abs(t) + W).bit_length() + 1))
    for al in alphas:
        be = 0
        while True:
            u = (1 << al) * 3 ** be
            if u > abs(t) + W:
                break
            for sg in (1, -1):
                lo, hi = t - W, t + W
                # sg*u*c in [lo,hi]
                if sg > 0:
                    clo, chi = -(-lo // u), hi // u
                else:
                    clo, chi = -(hi // u), (-lo) // u
                clo, chi = max(clo, 1), min(chi, cmax)
                for c in range(clo, chi + 1):
                    if c % 2 == 0 or c % 3 == 0:
                        continue
                    s = sg * u * c
                    if s and (s - t) % mod == 0:
                        res.append((s, c))
            be += 1
    return res


def run(word, cuts, Lmax, U0, Ub, cmax):
    w = next(w for w in WORDS if w['name'] == word)
    ms0, ns0, ss0 = history(w['edges'])
    ms = [ms0[i] for i in cuts]; ns = [ns0[i] for i in cuts]; ss = [ss0[i] for i in cuts]
    M, mp, mj = ms
    n1, n2 = ns[1] - ns[0], ns[2] - ns[1]
    s1, s2 = ss[1] - ss[0], ss[2] - ss[1]
    R1 = (mp << n1) - 3 ** s1 * M
    R2 = (mj << n2) - 3 ** s2 * mp
    best_joint = best_chrono = None
    tried = 0
    for L in range(1, Lmax + 1):
        for u0 in range(-U0, U0 + 1):
            if L * M + u0 <= 0:
                continue
            q0 = F(u0, L)
            t1 = L * R1 - 3 ** s1 * u0
            c1 = candidates(t1, n1, Ub, cmax)
            rows = []
            for s, c in c1:
                u1 = (s - t1) >> n1
                if L * mp + u1 <= 0:
                    continue
                q1 = F(u1, L)
                part = (M + 1) * height(q0) * height(q1) * c
                t2 = L * R2 - 3 ** s2 * u1
                c2 = candidates(t2, n2, Ub, cmax)
                bestrow = None
                for s_, c_ in c2:
                    u2 = (s_ - t2) >> n2
                    if L * mj + u2 <= 0:
                        continue
                    qs = [q0, q1, F(u2, L)]
                    if math.lcm(*(q.denominator for q in qs)) != L:
                        continue  # counted at its true common denominator
                    tried += 1
                    z = relation(ms, ns, ss, qs)
                    if z['zeros'] or 0 in z['Q']:
                        continue
                    Wst = F(z['Wstar'])
                    a0 = L*M+u0
                    h = out(math.gcd(*z['terms']))
                    bank_free = F((1 << v2(a0))*out(a0)*math.prod(out(q) for q in z['Q']), h**3)
                    require(bank_free <= Wst, 'bank-free price below the full paid price')
                    row = dict(W=Wst, V=str(bank_free), centers=[str(q) for q in qs],
                               Q=z['Q'], L=L, primitive=z['primitive'], H=z['H'], outside_gcd=h)
                    if bestrow is None or Wst < bestrow['W']:
                        bestrow = row
                if bestrow:
                    rows.append((part, abs(u1), bestrow))
                    if best_joint is None or bestrow['W'] < best_joint['W']:
                        best_joint = bestrow
            if rows:
                rows.sort(key=lambda r: (r[0], r[1]))
                ch = rows[0][2]
                if best_chrono is None or ch['W'] < best_chrono['W']:
                    best_chrono = ch
    fmt = lambda r: None if r is None else dict(r, W=str(r['W']), Wfloat=float(r['W']),
                                                primitive=r['primitive'])
    return dict(word=word, cuts=cuts, N=ns[2], S=ss[2], n=(n1, n2), s=(s1, s2),
                R=(R1, R2),
                params=dict(Lmax=Lmax, U0=U0, U=Ub, cmax=cmax), tried=tried,
                coupled=fmt(best_joint), chronological=fmt(best_chrono))


if __name__ == '__main__':
    cases = [('content_27', [0, 1, 2]), ('content_27', [0, 1, 3]), ('content_27', [0, 2, 3]),
             ('regular_ramp', [0, 1, 2]), ('shallow_burst', [0, 1, 2])]
    outrows = []
    for word, cuts in cases:
        r = run(word, cuts, Lmax=16, U0=8, Ub=256, cmax=256)
        require(r['coupled'] is not None and r['chronological'] is not None,
                'both rules have a nondegenerate completion')
        require(r['coupled']['W'] == r['chronological']['W'],
                'the finite controls do not distinguish the two rules')
        if word == 'content_27':
            expected = {(0,1,2): 16, (0,1,3): 128, (0,2,3): 144}[tuple(cuts)]
            require(F(r['coupled']['W']) == expected, 'recover the complete-cover minimum')
        else:
            original = next(w for w in WORDS if w['name'] == word)
            m0 = history(original['edges'])[0][0]
            require(F(r['coupled']['W']) == (m0+1)*49 and
                    r['coupled']['centers'] == ['0','0','0'],
                    'zero centers minimize the stated bounded rule on the control')
        outrows.append(r)
        print(json.dumps(r, default=str), flush=True)
    (OUT / 'coupling.json').write_text(json.dumps(outrows, indent=1, default=str))

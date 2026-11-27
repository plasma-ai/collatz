"""Exact first tests of greedy peeling, contiguous bank grouping and Pierce tails.

No source scan. Original exponents/ordinary parameters stay fixed. The stress
source is read modulo 2^480, not constructed as a two-billion-bit integer.
Nonpower tests use the first 128 retained literal blocks (or fewer at exit).
"""

from util.checking import need

from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import math

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
BASE = ROOT / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns"
spec = importlib.util.spec_from_file_location("cut_arithmetic", HERE / "divided_cuts.py")
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
spec = importlib.util.spec_from_file_location("periodic_guards", BASE / "power_separation/joint_residue_transfer/evidence/util/cuts.py")
cu = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cu)




def core(x):
    x = abs(x)
    need(x != 0, "nonzero core")
    x >>= a.v2(x)
    while x % 3 == 0:
        x //= 3
    return x


def logabs(x):
    if isinstance(x, F):
        return math.log2(abs(x.numerator)) - math.log2(x.denominator)
    return math.log2(abs(x))


def bank_partition(w, price=F(5, 2)):
    """Every contiguous group's exact normalized coefficient is charged.

    Report a dynamic-programming optimum for log2(product cores)+price*groups.
    This is only a diagnostic score: no uniform-rank theorem is presumed.
    Compare scores exactly after exponentiating by price.denominator; floats
    only display the winning score and coefficient heights.
    """
    if not w:
        return None
    T, O, ts, cl = a.switch_bank(w, None)
    ints = [c * 2**t * 3**o for _, c, t, o in ts]
    m = len(ints)
    vals2 = [a.v2(x) for x in ints]
    vals3 = [a.v3(x) for x in ints]
    need(all(x < y for x, y in zip(vals2, vals2[1:])), "bank two-order")
    need(all(x > y for x, y in zip(vals3, vals3[1:])), "bank three-order")
    groups = {}
    for i in range(m):
        total = 0
        for j in range(i, m):
            total += ints[j]
            need(a.v2(total) == vals2[i], "group minimum at two")
            need(a.v3(total) == vals3[j], "group minimum at three")
            c = total // (2**vals2[i] * 3**vals3[j])
            need(core(c) == abs(c), "group coefficient prime to six")
            groups[i, j] = c
    dp = [(1, [])]
    for j in range(1, m + 1):
        candidates = []
        for i in range(j):
            candidates.append((dp[i][0] * abs(groups[i, j - 1])**price.denominator * 2**price.numerator,
                               dp[i][1] + [[i, j - 1]]))
        dp.append(min(candidates))
    partition = dp[-1][1]
    return dict(T=T, O=O, bank_terms=m, price_per_group=str(price),
                unmerged_score=float(price) * m,
                optimum_score=logabs(dp[-1][0])/price.denominator, partition=partition,
                optimum_charge=sum(logabs(groups[tuple(p)]) for p in partition),
                all_merged_charge=logabs(groups[0, m - 1]),
                merged_three_span=vals3[0] - vals3[-1],
                odd_count_before_last_run=O-a.runs(w)[-1][0]*a.runs(w)[-1][1],
                group_coefficients=[str(groups[tuple(p)]) for p in partition])


def pierce(z, w, label):
    """Use runs that actually finish at a switch, not a truncated terminal run."""
    if not w:
        return dict(label=label, switch_count=0)
    rr = a.runs(w)
    y = 22*z+7
    q = F(y + a.CENTRE[rr[0][0]], 72)
    qs = [q]
    gs = []
    rows = []
    T = O = 0
    # Reorient the alternating remainders so every step is q_next=1-A*q.
    # For initial 2, q0 positive. For initial 3, q0 negative.
    orient = 1 if rr[0][0] == 2 else -1
    qs[0] *= orient
    q = qs[0]
    for r, (d, n) in enumerate(rr[:-1]):
        for _ in range(n):
            znew, rem = divmod(3**d*z + 2**d, 2**(d+1))
            need(rem == 0 and a.v2(z) == d, "same ordinary literal source")
            z = znew
        need(a.v2(z) == rr[r+1][0], "actual switch endpoint")
        g = F(2**((d+1)*n), 3**(d*n))
        qnext = 1-q/g
        expected = orient * (-1)**(r+1) * F(22*z+7+a.CENTRE[rr[r+1][0]], 72)
        need(qnext == expected, "Pierce remainder recurrence")
        if qnext.denominator == 1 and q.denominator == 1:
            need(core(qnext.numerator-1) == core(q.numerator), "core transport q_next-1")
        T += (d+1)*n
        O += d*n
        gs.append(g)
        qs.append(qnext)
        rows.append(dict(T=T, O=O, sign=1 if qnext>0 else -1,
                         remainder_bits=logabs(qnext), denominator=qnext.denominator,
                         remainder_core_bits=(logabs(core(qnext.numerator)) if qnext.denominator==1 else None),
                         strict_size_growth=abs(qnext)>abs(q)))
        q = qnext
    # One finite real tail: all reference tails lie strictly between 0 and 1.
    reals = [F(1,2)]
    for g in reversed(gs):
        reals.append(g*(1-reals[-1]))
    reals.reverse()
    need(all(0<x<1 for x in reals), "real remainder interval")
    beta = qs[0]-reals[0]
    mult = F(1)
    for j, q in enumerate(qs):
        if j:
            mult *= -1/gs[j-1]
        need(q-reals[j] == mult*beta, "rescaled difference is invariant")
    return dict(label=label, switch_count=len(gs),
                initial_remainder_bits=logabs(qs[0]), initial_sign=1 if qs[0]>0 else -1,
                initial_denominator=qs[0].denominator,
                real_initial_num=str(reals[0].numerator), real_initial_den=str(reals[0].denominator),
                cuts=rows, all_sizes_grow=all(r['strict_size_growth'] for r in rows))


def main():
    out = {}
    words = {}
    for N in (122420, 5334230, 1215047510):
        w, ends, ex = a.word_from_res(a.zres(N, 480), 480)
        acc = w[:-1]
        words[str(N)] = acc
        T, O, ts, c = a.switch_bank(acc, None)
        mod = 1 << 480
        S = (7*pow(3, N+O, mod)+sum(b*2**t*pow(3,o,mod) for _,b,t,o in ts))%mod
        zend, prec = ends[-2]
        need(a.v2res(S,480) == T+a.v2res(22*zend+7+c,prec), "power bank valuation")
        need(all(core(b) == 1 for _,b,_,_ in ts), "fixed power bank coefficient charge")
        out[str(N)] = dict(accepted=''.join(map(str,acc)), departure=''.join(map(str,w)),
                          exit_depth=ex, bank_precision=a.v2res(S,480),
                          partition=bank_partition(acc))
        if N < 10000000:
            z = 7*(3**N-1)//22
            out[str(N)]['pierce'] = pierce(z, acc, str(N))
    out['nonpowers'] = []
    for label in ('weak_fake','strong_fake'):
        row = json.loads((BASE/f'terminal_bank/evidence/assets/{label}.json').read_text())
        U = int(row['U_hex'],16)
        z = 7*(U-1)//22
        w = [int(c) for c in row['word'][:128]]
        out['nonpowers'].append(dict(label=label, scope='first 128 retained literal blocks',
                                    source_core_bits=logabs(core(7*U)),
                                    partition=bank_partition(w), pierce=pierce(z,w,label)))
    out['periodic'] = []
    for u,n,C in (((2,3),58,68),((2,3),59,76),((2,2,3),151,268),
                  ((2,2,3),149,352),((2,2,3),213,940),((2,3,3),33,2512),((2,3,3),37,2044)):
        rec,z = cu.periodic_fixture(u,n,C)
        w = [int(c) for c in rec['future_word']]
        Q,E,o,t = (rec[k] for k in ('Q','E_u','o','t'))
        row = dict(period=''.join(map(str,u)),n=n,C=C,slope=f'{t}/{o}',future=rec['future_word'],
                   literal_guard_depth=a.v2(z), ordinary_root_bits=rec.get('root_bits'))
        if w:
            T,O,ts,cl = a.switch_bank(w,None)
            K0=(7+a.CENTRE[w[0]])*Q-22*E
            yy=22*z+7
            for d in w:
                yy=9*(yy+9)//8 if d==2 else 9*(3*yy+11)//16
            rhs=22*C*3**(o*n+O)+K0*3**O+sum(Q*b*2**tt*3**oo for _,b,tt,oo in ts[1:])
            need(Q*2**T*(yy+cl)==rhs,"periodic power bank")
            row['charge'] = dict(lead=logabs(core(22*C)), initial=logabs(core(K0)),
                                 each_switch=logabs(core(72*Q)), switches=len(ts)-1)
            row['pierce']=pierce(z,w,row['period'])
        out['periodic'].append(row)
    # Exact two-term merger costs, including a zero-cost short two gap.
    out['mergers']=[dict(d=d,n=n,time=(d+1)*n, coefficient=str(3**(d*n)-2**((d+1)*n)),
                          charge=logabs(3**(d*n)-2**((d+1)*n)))
                    for d in (2,3) for n in range(1,9)]
    # Algebraic threshold correction: R <= (2T+1)/7, k <= (T+3)/7.
    L=math.log2(3)
    need(3**959<2**1520,"exact logarithm bound proving lambda<19/20")
    out['thresholds']=dict(L=L, power_L4769_lambda=28*L/(80-21*L),
                            c0_eta_half_lambda=(L/2)/(1-3*L/8),
                            eta_half_old_condition=1.19/2,
                            required='2c/7 + eta*(1+3*log2(3)/4) < 1')
    # Native negative cycle and quinary literal prefix, distinct from nonpowers.
    need((9*4-4)//8==4,"signed literal depth-two cycle")
    signed_centre_form=4-4
    need(signed_centre_form==0,"signed source-centre degeneracy")
    z=14743768
    for d in (3,3,2,2,2,3):
        need(a.v2(z)==d,"quinary literal departure")
        z,r=divmod(5**d*z+2**d,2**(d+1))
        need(r==0,"quinary exact division")
    need(z==214550063188,"quinary endpoint")
    out['native_controls']=dict(signed_zero_form=True, quinary_endpoint=z,
                                note='The real expansion and telescoping calculations also hold for five; no exclusion follows.')
    return out

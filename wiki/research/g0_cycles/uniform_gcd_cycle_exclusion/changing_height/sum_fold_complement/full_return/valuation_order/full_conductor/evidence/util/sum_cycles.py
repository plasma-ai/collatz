"""Exact first tests of sum-conditioned ordinary pairing, not a uniform census.

Find all cycles reached by specified finite starts of 3S+(2^H+1).
For each retained cycle, test every ordinary pair over its least S, allowing
arbitrarily many circuits of that sum cycle. No search cap counts as closure.
"""
from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path


def val2(n):
    return (n & -n).bit_length() - 1

def sum_cycles(H, factor=8, cap=200000):
    B = 1 << H
    f = B + 1
    known = set()
    cycles = set()
    unresolved = []
    for start in range(1, factor*f + 1, 2):
        path, at = [], {}
        x = start
        while x not in known and x not in at:
            if len(path) >= cap or x.bit_length() > 10000:
                unresolved.append(start)
                break
            at[x] = len(path)
            path.append(x)
            n = 3*x + f
            x = n >> val2(n)
        else:
            if x in at:
                cyc = path[at[x]:]
                k = cyc.index(min(cyc))
                cycles.add(tuple(cyc[k:] + cyc[:k]))
            known.update(path)
    return sorted(cycles), unresolved, len(known)

def induced_pair(H, cyc, sigma, p=3, f=1):
    """One complete sum circuit, or exact first failure, with literal valuations."""
    B = 1 << H
    l = cyc[0] - B*sigma
    reversals = 0
    for j, S in enumerate(cyc):
        if l + B*sigma != S or not (l > sigma > 0 and l%2 and sigma%2):
            raise ArithmeticError('Invalid pair input')
        if l >= B*B*sigma:
            return None, dict(j=j,reason='outside positive closed-return cone')
        alpha = val2(p*S + f*(B+1))
        u, v = p*l+f, p*sigma+f
        el, es = val2(u), val2(v)
        if el == es == alpha:
            l, sigma = u >> el, v >> es
        elif alpha > H and el == alpha+H and es == alpha-H:
            l, sigma = v >> es, u >> el
            reversals += 1
        else:
            return None, dict(j=j, l=l, sigma=sigma, alpha=alpha,
                              el=el, es=es)
        if l+B*sigma != cyc[(j+1)%len(cyc)]:
            raise ArithmeticError('Sum transport failed')
    return (sigma, reversals), None

def pair_graph(H, cyc):
    B = 1 << H
    # sigma odd and (B+1)*sigma < S_min, including every inverse pair.
    lower=max(1,cyc[0]//(B*(B+1))+1)
    lower += 1-lower%2
    states = list(range(lower, (cyc[0]-1)//(B+1)+1, 2))
    edges = {}
    failures = Counter()
    for sigma in states:
        ans, fail = induced_pair(H, cyc, sigma)
        if ans is None:
            failures[str(fail['j'])] += 1
        else:
            if ans[0] not in states:
                raise ArithmeticError('Return leaves complete state set')
            edges[sigma] = ans
    found, checked = [], set()
    for start in states:
        at, path = {}, []
        x = start
        while x in edges and x not in checked and x not in at:
            at[x] = len(path)
            path.append(x)
            x = edges[x][0]
        if x in at:
            cycle = path[at[x]:]
            r = sum(edges[s][1] for s in cycle)
            found.append(dict(sigmas=cycle, reversals=r))
        checked.update(path)
    return dict(states=len(states), edges=len(edges), cycles=found,
                failures=dict(failures), state_values=states,
                edge_values={str(k): v for k, v in edges.items()})

def coefficients(beta, reversals):
    t, a = len(beta), sum(beta)
    E = O = A = parity = 0
    for j, e in enumerate(beta):
        term = 3**(t-1-j) * (1 << A)
        if parity:
            O += term
        else:
            E += term
        A += e
        parity ^= j in reversals
    return E, O, (1 << a)-3**t, (1 << a)+3**t

def literal_word(H,beta,R):
    left,right=[],[]
    sign=1
    for j,e in enumerate(beta):
        if j in R:
            left.append(e+sign*H)
            right.append(e-sign*H)
            sign=-sign
        else:
            left.append(e)
            right.append(e)
    return left+right

def is_primitive(word):
    n=len(word)
    pi=[0]*n
    for i in range(1,n):
        j=pi[i-1]
        while j and word[i]!=word[j]:
            j=pi[j-1]
        if word[i]==word[j]:
            j+=1
        pi[i]=j
    period=n-pi[-1]
    return period==n or n%period!=0

def residue_tests(H, cyc, max_slots=13):
    """Odd reversal sets containing the distinguished final eligible slot.

    Primitive rank, global minimality and E_min are not inferred.
    The only independence expectation is for the actual complete difference
    residue, conditioned on the sum loop; it is recorded as a rational number.
    """
    B = 1 << H
    beta0 = [val2(3*S+B+1) for S in cyc]
    slots0 = [j for j, e in enumerate(beta0) if e > H]
    if not slots0:
        return []
    rows = []
    # Rotate so the distinguished eligible slot is the last position.
    k = (slots0[0] + 1) % len(beta0)
    beta0 = beta0[k:] + beta0[:k]
    for copies in range(1, max_slots//len(slots0)+1):
        beta = beta0*copies
        t, a = len(beta), sum(beta)
        slots = [j for j, e in enumerate(beta) if e > H]
        D, M = (1 << a)-3**t, (1 << a)+3**t
        gd, gm = gcd(D,B+1), gcd(M,B-1)
        if gd <= 1 or gm <= 3:
            continue
        qd, qm = D//gd, M//gm
        counts, total, joint = Counter(), 0, 0
        primitive_counts, primitive_gcd = Counter(),Counter()
        prime_hist={p:Counter() for p in (5,7,11,13,17,19,31,41,137) if qm%p==0}
        g_hist = Counter()
        examples = []
        # Last position is forced reversed, so the chosen cut follows reversal.
        for bits in range(1 << (len(slots)-1)):
            if bits.bit_count()%2:
                continue
            R = {slots[j] for j in range(len(slots)-1) if bits>>j&1}
            R.add(slots[-1])
            E, O, DD, MM = coefficients(beta,R)
            if (DD,MM)!=(D,M) or (E+O)%qd:
                raise ArithmeticError('Sum conditioning failed')
            residue = (E-O)%qm
            total += 1
            counts[residue] += 1
            g_hist[gcd(E-O,qm)] += 1
            if is_primitive(literal_word(H,beta,R)):
                primitive_counts[residue]+=1
                primitive_gcd[gcd(E-O,qm)]+=1
                for p,hist in prime_hist.items():
                    hist[(E-O)%p]+=1
            if residue == 0:
                joint += 1
            if len(examples) < 3:
                examples.append(dict(R=sorted(R), residue=str(residue)))
        mean = Fraction(total,qm)
        rows.append(dict(H=H, minimum=cyc[0], copies=copies,t=t,a=a,
                         slots=len(slots), gd=gd,gm=gm, qd=str(qd),qm=str(qm),
                         words=total,joint=joint, distinct=len(counts),
                         maximum_multiplicity=max(counts.values()),
                         primitive_words=sum(primitive_counts.values()),
                         primitive_joint=primitive_counts[0],
                         primitive_gcd_histogram={str(k):v for k,v in sorted(primitive_gcd.items())},
                         primitive_small_prime_residues={str(p):dict(hist) for p,hist in prime_hist.items()},
                         independence_expectation=str(mean),
                         gcd_histogram={str(k):v for k,v in sorted(g_hist.items())},
                         examples=examples))
    return rows

def main():
    report = []
    for H in range(2,13):
        cycles, unresolved, visited = sum_cycles(H)
        rows = []
        for cyc in cycles:
            beta = [val2(3*S+(1 << H)+1) for S in cyc]
            graph = pair_graph(H,cyc)
            marginal = residue_tests(H,cyc)
            rows.append(dict(values=cyc, word=beta,
                             denominator=((1 << H)+1)//gcd(cyc[0],(1 << H)+1),
                             high=sum(e>H for e in beta),graph=graph,
                             marginals=marginal))
        report.append(dict(H=H,unresolved=unresolved,visited=visited,cycles=rows))
    return report

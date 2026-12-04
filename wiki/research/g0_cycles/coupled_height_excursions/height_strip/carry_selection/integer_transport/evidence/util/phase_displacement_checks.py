"""Full phase displacement, the seam defect, and finite supplier controls."""

import json
from fractions import Fraction as F
from pathlib import Path

from .cut_spacing import source_values, signed_coordinates, valuation, check_cut
from .model import profile, numerator, legal_heights, replay, rho
from .ordered_reset_checks import concat, power
from .return_words import PRE, MID, SUF, BPAIR, LOOPS, signed_check


ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def legal_count(alpha, heights, cap=None):
    count = 0
    for first in range(heights[0]+1):
        current = {first: 1}
        for i in range(1, len(alpha)):
            following = {}
            for previous, multiplicity in current.items():
                for value in range(max(0, previous+1-alpha[i-1]), heights[i]+1):
                    following[value] = following.get(value, 0)+multiplicity
            current = following
        count += sum(n for q, n in current.items() if alpha[-1]+first-q >= 1)
        if cap is not None and count > cap:
            return count
    return count


def power_height(value):
    if value.denominator != 1 or value <= 0:
        return None
    n = int(value)
    return n.bit_length()-1 if n & (n-1) == 0 else None


def native_displacement(need):
    rows = json.loads((ASSETS/'modular_transport.json').read_text())['sources']
    switch_values = {'den11': F(3,11), 'den24917': F(9047,24917),
                     'den1753': F(6235,1753), 'forcing59': F(47,59),
                     'forcing2741': F(9105,2741), 'L1077': F(425755,439291),
                     'W1016': F(1), 'W2337': F(1)}
    singles = targets = 0
    for row in rows:
        word = tuple(row['word'])
        forcing, _ = source_values(word, need)
        p = profile(word)
        switches = [i for i in range(p['t']) if p['U'][i]*p['U'][i+1] < 0]
        if len(switches) != 1:
            continue
        singles += 1
        cut = switches[0]
        p = profile(word[cut:]+word[:cut])
        if row['name'] in switch_values:
            need(abs(p['U'][0]) == switch_values[row['name']], 'exact control seam displacement')
        t, c = p['t'], p['c']
        P = [forcing*(s+u)/2 for s, u in zip(p['S'], p['U'])]
        Q = [forcing*(s-u)/2 for s, u in zip(p['S'], p['U'])]
        B = [min(x, y) for x, y in zip(P, Q)]
        L = [(2**p['alpha'][i]*B[i+1]-3*B[i])/forcing for i in range(t)]
        need(L[0] == 1+3*abs(p['U'][0]), 'single-switch minimum forcing')
        need(3*c[0]-2**p['alpha'][-1]*c[-1] == -p['D'], 'cyclic coefficient defect is minus D')
        need(all(3*c[j] == 2**p['alpha'][j-1]*c[j-1] for j in range(1,t)), 'internal carry telescoping')
        need(p['D']*P[0]/forcing-numerator(c,p['ell'][:t]) == 2**p['a']*p['U'][0], 'source to fixed-point identity')
        if p['U'][0].denominator == 1:
            need(F(2**p['a'], p['D'])*abs(p['U'][0]) > 1, 'integral U excludes absolute near coincidence')
        for first in range(p['H'][0]+1):
            k = forcing*(L[0]-2**first)/3
            if k.denominator != 1:
                continue
            edited = [forcing*l for l in L]
            edited[0] -= 3*k
            edited[-1] += 2**p['alpha'][-1]*k
            need(sum(cj*lj for cj,lj in zip(c,edited)) == p['D']*(B[0]+k), 'backward seam carry moves the endpoint')
            q = [power_height(value/forcing) for value in edited]
            in_strip = all(v is not None and 0 <= v <= H for v,H in zip(q,p['H'][:t]))
            legal = in_strip and all(p['alpha'][i]+q[(i+1)%t]-q[i] >= 1 for i in range(t))
            need(not legal, 'a correction with untouched phases cannot legalize')
        if legal_count(p['alpha'], p['H'][:t], 20000) > 20000:
            continue
        for q in legal_heights(p['alpha'], p['H'][:t]):
            N = numerator(c, q)
            if forcing*N % p['D']:
                continue
            start = forcing*N//p['D']
            path = replay(p, start, forcing)
            need(path is not None and path[-1] == start, 'accepted target closes literally')
            need(all(r != a and r != b for r,a,b in zip(path[:-1],P[:t],Q[:t])), 'target avoids both source tracks at every phase')
            targets += 1
    need((len(rows), singles, targets) == (16,14,6502), 'stated native displacement scope')


def local_cut_controls(data, need):
    expectations = [(233,647,F(8,233),F(313,233)), (499,4189,F(1114,499),F(1853,499))]
    for word, (expected_f, minimum, real_gap, state_core) in zip(data['words'][:2], expectations):
        w = tuple(word)
        f, xs = source_values(w, need)
        p = signed_coordinates(w, f, xs, need)
        need(f == expected_f and min(xs) == minimum and min(xs) > f, 'exact full-U size witness')
        need(all(u.denominator == 1 for u in p['U']) and len(set(p['H'])) > 1, 'complete U and changing height')
        need(all(s.denominator == f for s in p['S']), 'unit S is nonordinary at every phase')
        ordered = sorted(xs)
        need(F(min(b-a for a,b in zip(ordered,ordered[1:])), f) == real_gap, 'complete real-gap minimum')
        pairs = []
        for i in range(len(w)):
            for j in range(i+1,len(w)):
                if (p['h'][i],p['U'][i]) == (p['h'][j],p['U'][j]):
                    gap = abs(xs[j]-xs[i])
                    need(F(gap,f*2**valuation(gap,2)*3**valuation(gap,3)) == state_core, 'all repeated-state cuts fail')
                    need(w[i:j] == (2,), 'these return centers are the allowed fixed point')
                    pairs.append((i,j))
        need(len(pairs) == 2, 'complete equal-state pair list')
        pair, expected = ((1,4), F(1,233)) if f == 233 else ((4,7), F(17,499))
        cert = check_cut(w, f, xs, *pair, need)
        need(abs(F(cert['quotient'])) == expected, 'unrestricted exact valuation cut repairs the restriction')
    w = tuple(data['words'][2])
    f, xs = source_values(w, need)
    p = signed_coordinates(w,f,xs,need)
    need(f == 1090879 and min(xs) == 1490369 and min(xs)>f, 'nonintegral-center source size')
    need(all(u.denominator == 1 for u in p['U']) and len(set(p['H'])) > 1, 'nonintegral-center source has complete U')
    need((p['h'][6],p['U'][6]) == (p['h'][9],p['U'][9]) == (-2,F(21)), 'proper identical signed endpoints')
    A, B = w[6:9], w[24:27]
    need(A == (1,3,1) and B == (1,1,3), 'paired return words')
    ca = F(rho(A),2**sum(A)-3**len(A))
    cb = F(rho(B),2**sum(B)-3**len(B))
    need((ca,cb) == (F(31,5),F(19,5)) and 4*ca-cb == 21, 'integral U relation between nonintegral centers')
    need((f*ca).denominator == (f*cb).denominator == 5, 'actual forcing does not restore center integrality')
    for row in data['shorter_cycles']:
        f, xs, w = row['forcing'], row['phases'], row['word']
        need(len(xs) == len(w) == len(set(xs)) > 1, 'shorter nonfixed primitive control')
        need(all(x>0 and x%2 for x in xs), 'shorter ordinary positive phases')
        need(all(3*x+f == 2**w[i]*xs[(i+1)%len(xs)] for i,x in enumerate(xs)), 'all shorter-cycle transitions')
        need(len(xs) < (16 if f == 233 else 20), 'global leastness is absent')


def balanced_controls(data, need):
    lower = concat(power(BPAIR,4),LOOPS['C'])
    upper = concat(power(BPAIR,5),LOOPS['C'])
    expected = [(10481,16612),(9151,14504),(7821,12396),(6491,10288),(5161,8180)]
    for row, (t,a) in zip(data['balanced'], expected, strict=True):
        need(set(row['sequence']) <= {'E','F'}, 'two exact paired return macros')
        pair = concat(PRE,MID,*(upper if v=='E' else lower for v in row['sequence']),SUF)
        signed_check(*pair,need)
        word = pair[0]+pair[1]
        f,xs = source_values(word,need)
        need(len(word)==2*t and sum(word)==2*a and (2**a-3**t)%f==0, 'near-critical full-U closed source')
        need(min(xs)>f, 'balanced source minimum exceeds one')
        gap = abs(xs[1]-xs[0])
        need(F(gap,f*2**valuation(gap,2)) > 1, 'crossing-local cut fails on balanced stress source')
        check_cut(word,f,xs,*row['pair'],need)


def amplitude_control(need):
    path = ASSETS.parents[7]/'theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
    word = tuple(json.loads(path.read_text()))
    f, xs = source_values(word, need)
    need((len(word),sum(word)) == (306,485), 'amplitude-only control is outside even-even totals')
    need(min(xs)>3390*f and max(xs)>779521*min(xs), 'large minimum and amplitude control')
    for i,x in enumerate(xs):
        for y in xs[i+1:]:
            gap = abs(y-x)
            core = gap//(gap & -gap)
            need(core >= f, 'amplitude-only control has no strict dyadic cut')
            need(core//3**valuation(core,3) >= f, 'amplitude-only control has no strict mixed cut')


def check_phase_displacement(need):
    data = json.loads((ASSETS/'full_phase_controls.json').read_text())
    native_displacement(need)
    local_cut_controls(data,need)
    balanced_controls(data,need)
    amplitude_control(need)

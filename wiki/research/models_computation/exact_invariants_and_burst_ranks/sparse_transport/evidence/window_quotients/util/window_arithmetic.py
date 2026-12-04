"""Exact first tests of past residues and small original-source cylinders."""
from pathlib import Path
from bisect import bisect_left, bisect_right
from fractions import Fraction
from math import gcd, isqrt
import json
import sys

sys.set_int_max_str_digits(0)
EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = EVIDENCE / 'output'
CORPUS = EVIDENCE.parent
sys.path[:0] = [str(CORPUS / 'windows/util'), str(CORPUS / 'arithmetic/util')]
from flint import fmpz_mat
import balanced
from codewords import codes
from tools import Checker
CHECKER = Checker(quiet=True)
balanced.m.CHECKER = CHECKER

A, B, d = 3**40, 2**63, 3**19
M = A-B
c0 = 8*d+2**33

def need(value, message):
    if not CHECKER.check(message, bool(value)):
        raise RuntimeError(message)

def v2(x):
    return (abs(x) & -abs(x)).bit_length()-1 if x else None

def kernel(bits, t, w, N):
    matrix = fmpz_mat([bits[t+i:t+i+w] for i in range(N)])
    h, u = matrix.hnf(transform=True)
    need(u*matrix == h and abs(int(u.det())) == 1, 'full integral kernel')
    rows = [[int(u[i,j]) for j in range(N)] for i in range(N)
            if all(h[i,j] == 0 for j in range(w))]
    return [list(map(int, row)) for row in fmpz_mat(rows).lll().tolist()]

def carry(c, bits, t, w):
    D = max(i for i,x in enumerate(c) if x)
    T = 0
    for j in range(len(bits)-t-D-w):
        boundary = sum(x*bits[t+i+w+j] for i,x in enumerate(c) if x)
        T = A*T + B**j*boundary
        if T and v2(T) < 63*(j+1):
            return {'u': j+1, 's': v2(T)}
    return None

def native_tests():
    assets = CORPUS / 'windows/assets'
    saved = json.loads((assets / 'actual_sources.json').read_text())
    carry_saved = json.loads((assets / 'controls.json').read_text())['native']
    words = codes(640)
    out = []
    for item in saved:
        name = item['code']
        bits = words[name][:item['L']]
        original = balanced.source_test(bits, replay=True)
        need(original == item['source'], 'unchanged complete source and companion')
        R = int(original['R'])
        Y = [int(item['Y0'])]
        for e in bits:
            numerator = A*Y[-1] + M*d*e
            need(numerator % B == 0, 'actual path integrality')
            Y.append(numerator//B)
        need(all(y % d == 0 for y in Y[1:]), 'normalization after first pair')
        need(all(y % M == c0 for y in Y), 'native congruence retained')
        old = next(x for x in carry_saved if x['code'] == name)['certificate']
        oldc = old['coefficients']
        oldzero = sum(x*Y[i] for i,x in enumerate(oldc))
        # Translating an old zero-boundary relation gives zero past residues.
        shifted = []
        for t in range(1, 9):
            Z = sum(x*Y[t+i] for i,x in enumerate(oldc))
            need(B**t*Z == A**t*oldzero, 'shift of old contact relation')
            need(Z % A**t == 0, 'old contacts force past-residue failure')
            shifted.append(t)
        tests = []
        for t in (1,2,4,8):
            w, N = 16, 32
            rows = kernel(bits, t, w, N)
            summary = dict(t=t, w=w, N=N, vectors=len(rows), native=0,
                           past=0, carry=0, past_only=0, exact_zero=0,
                           max_past_depth=t)
            best = None
            for c in rows:
                D = max(i for i,x in enumerate(c) if x)
                H = sum(map(abs,c))
                Z = sum(x*Y[t+i] for i,x in enumerate(c))
                need(Z % B**w == 0, 'actual forward divisibility')
                past_modulus = A**t
                past = M*d*sum(
                    B**j * A**(t-1-j)*sum(x*bits[i+j] for i,x in enumerate(c))
                    for j in range(t)) * pow(B, -t, past_modulus) % past_modulus
                need(Z % past_modulus == past, 'code-only past residue')
                native = sum(c) % M != 0
                detector = carry(c, bits, t, w)
                if detector:
                    need(v2(Z) == 63*w+detector['s'], 'exact carry valuation')
                summary['native'] += native
                summary['past'] += bool(past)
                summary['carry'] += detector is not None
                summary['past_only'] += bool(past) and not native and detector is None
                summary['exact_zero'] += Z == 0
                # Exact height comparison with the original source cap.
                need(abs(Z)*B**(t+D) <= H*A**(t+D)*(Y[0]+d), 'original height')
                if past:
                    need(B**(w+t+D) <= H*A**(t+D)*(Y[0]+d), 'no discarded source')
                    record = dict(coefficients=c, H=H, D=D, past=str(past),
                                  native=native, carry=detector, Z=str(Z))
                    if best is None or H < best['H']:
                        best = record
            summary['best_past'] = best
            tests.append(summary)
        out.append(dict(code=name, original=original, atom_numerator=4,
                        atom_denominator=str(R*R), old_shift_zero=shifted,
                        normalized_V1=str(Y[1]//d), tests=tests))
        print(name, [(x['t'],x['past'],x['native'],x['carry'],x['exact_zero'])
                     for x in tests], flush=True)
    return out

def sums(weights, modulus):
    vals = [(0, 0)]
    for i, x in enumerate(weights):
        vals += [((v+x) % modulus, mask | (1 << i)) for v,mask in vals]
    return sorted(vals)

def count_pairs(left, right, modulus, X):
    ys = [v for v,mask in right]
    total = 0
    for x,_ in left:
        # x+y belongs to [0,X] or [modulus, modulus+X].
        for offset in (0,modulus):
            total += bisect_right(ys, offset+X-x)-bisect_left(ys, offset-x)
    return total

def cylinder_tests():
    out = []
    for L in (1,2,4,8,12,16,20,24):
        modulus = B**L
        weights = [(-M*pow(A,-i-1,modulus)*B**i) % modulus for i in range(L)]
        split = L//2
        left, right = sums(weights[:split],modulus), sums(weights[split:],modulus)
        right_values = [y for y,m in right]
        best = None
        for x,m in left:
            # The minimum positive modular sum is first or just after wrapping.
            for idx in (0,1,bisect_left(right_values,modulus-x),bisect_right(right_values,modulus-x)):
                if idx >= len(right):
                    continue
                y,n = right[idx]
                value = (x+y) % modulus
                mask = m | (n << split)
                if value and (best is None or value < best[0]):
                    best = value,mask
        need(best is not None, 'positive finite cylinder exists')
        V = best[0]
        bits = [(best[1] >> i) & 1 for i in range(L)]
        for e in bits:
            need((V+e) % B == 0, 'minimum-cylinder literal guard')
            V = A*(V+e)//B-e
        need(V < A**L, 'small past endpoint follows automatically')
        # This contains every proposed X<=2^(cL/2), c<63.
        X = isqrt(modulus)
        count = count_pairs(left,right,modulus,X)
        if L <= 12:
            brute = sorted((x+y) % modulus for x,_ in left for y,_ in right)
            need(len(set(brute)) == 2**L, 'unique code cylinders')
            need(best[0] == brute[1], 'meet-in-the-middle minimum')
            need(count == bisect_right(brute,X), 'exact interval count')
        row = dict(L=L, minimum_positive=str(best[0]), minimum_bits=best[0].bit_length(),
                   code=bits, X=str(X), count_including_zero=count,
                   joint_count_including_zero=count,
                   matched_endpoint_upper=str((A**L*(X+1)-1)//B**L))
        out.append(row)
        print('cylinders',L,'minimum_bits',row['minimum_bits'],'count',count,flush=True)
    return out

def controls():
    # Future/past double counting and signed eta identity, on complete finite orbits.
    for aa,bb in ((A,B),(3,2),(5,4)):
        mm = aa-bb
        for L in range(1,9):
            modulus=bb**L
            for mask in range(1 << L):
                bits=[(mask >> i)&1 for i in range(L)]
                V0=(-mm*sum(e*pow(aa,-i-1,modulus)*bb**i
                            for i,e in enumerate(bits)))%modulus
                V=V0
                for e in bits:
                    need((V+e)%bb == 0, 'control code guard')
                    V=aa*(V+e)//bb-e
                need(0 <= V and V < aa**L, 'dual least residues')
                need(V*bb**L <= aa**L*(V0+1)-bb**L, 'joint height automatic')
    return {'all_matched_past_heights_automatic':True}

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv)>1 else 'all'
    result = {}
    if mode in ('all','native'):
        result['native'] = native_tests()
    if mode in ('all','cylinders'):
        result['cylinders'] = cylinder_tests()
        result['controls'] = controls()
    (ROOT / ('three_place_'+mode+'.json')).write_text(json.dumps(result,indent=2)+'\n')

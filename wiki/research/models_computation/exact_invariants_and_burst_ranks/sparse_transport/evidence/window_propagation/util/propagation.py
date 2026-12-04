"""Deciding first tests for propagation, two-place repair, and block regrouping.

Run at nice 10 under the memory wrapper. Native fixtures keep the four already
retained originals; the small coefficient control is explicitly a different map.
These tests do not prove a uniform selector or a full positive exit estimate.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, comb
import json
import sys

EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = EVIDENCE / 'output'
CORPUS = EVIDENCE.parent
SAVED = json.loads((EVIDENCE / 'assets/witnesses.json').read_text())['native']
sys.path[:0] = [str(CORPUS / 'windows/util'), str(CORPUS / 'arithmetic/util')]
sys.set_int_max_str_digits(0)
from flint import fmpz_mat
from codewords import codes
import balanced
from tools import Checker

CHECKER = Checker(quiet=True)
balanced.m.CHECKER = CHECKER
A, B, d = 3**40, 2**63, 3**19
M, c0 = A-B, 8*d+2**33
checks = 0


def need(ok, label):
    global checks
    checks += 1
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def v2(x):
    return (abs(x) & -abs(x)).bit_length()-1 if x else None


def mass(c):
    return sum(max(x, 0) for x in c), sum(max(-x, 0) for x in c)


def affine(bits, t, c):
    D = len(c)-1
    U = sum(x*A**i*B**(D-i) for i, x in enumerate(c))
    V = sum(x*sum(A**(i-1-j)*B**(D-i+j)*bits[t+j] for j in range(i))
            for i, x in enumerate(c))
    return U, V


def multiply(h):
    return [-A*h[0]] + [B*h[i-1]-A*h[i] for i in range(1, len(h))] + [B*h[-1]]


def native():
    out = []
    words = codes(640)
    saved = json.loads((CORPUS / 'windows/assets/actual_sources.json').read_text())
    for item in saved:
        bits = words[item['code']][:item['L']]
        source = balanced.source_test(bits, replay=True)
        need(source == item['source'], 'same complete native original and companion')
        Y = [int(item['Y0'])]
        for e in bits:
            numerator = A*Y[-1]+M*d*e
            need(numerator % B == 0, 'native integral recurrence')
            Y.append(numerator//B)
        need(all(y % M == c0 for y in Y), 'native source congruence')
        need(gcd(c0, M) == gcd(d, M) == 1, 'native source line is primitive')
        need(all(value % d == 0 for value in Y[1:]), 'integral source normalization after the first pair')
        need(Y[0]+d < 7*M*int(source['R']), 'unchanged full source height')

        # A complete lower bound, not an unsuccessful short-vector search.
        t = 1
        D = len(bits)-t
        lower = (M*(Y[t]//d)+A**D-B**D-1)//(A**D-B**D)
        need(lower > B*B, 'every nonzero-image annihilator costs more than B squared')
        need(lower.bit_length() == SAVED[item['code']]['primitive_lower_bits'], 'published universal primitive bound')

        # The requested short-annihilator test on the first 40 pair windows.
        N = 40
        mat = fmpz_mat([[y] for y in Y[t:t+N]])
        hh, uu = mat.hnf(transform=True)
        need(uu*mat == hh and abs(int(uu.det())) == 1, 'full integer annihilator lattice')
        rows = [list(map(int, uu.tolist()[i])) for i in range(N) if hh[i, 0] == 0]
        saved_rows = SAVED[item['code']]['annihilator_basis']
        need(fmpz_mat(saved_rows).hnf() == fmpz_mat(rows).hnf(), 'retained basis is the full integer annihilator lattice')
        reduced = fmpz_mat(saved_rows)
        pool = []
        primitive = []
        for row in reduced.tolist():
            c = list(map(int, row))
            H = sum(map(abs, c))
            need(dot(c, Y[t:t+N]) == 0, 'actual annihilator')
            U, V = affine(bits, t, c)
            if (U, V) != (0, 0):
                need(U % M == 0 and V == -(U//M)*(Y[t]//d), 'nonzero source line retained')
                zs = [dot(c, Y[t+j:t+j+N]) for j in range(len(Y)-t-N+1)]
                need(all(z % (M*d) == 0 for z in zs), 'normalized zero-start carries are integral')
                ks = [z//(M*d) for z in zs]
                ss = [dot(c, bits[t+j:t+j+N]) for j in range(len(ks)-1)]
                need(all(B*ks[j+1] == A*ks[j]+ss[j] for j in range(len(ss))),
                     'primitive actual carry replay')
                primitive.append(dict(H=str(H), H_bits=H.bit_length(), coefficients=c,
                                      U=str(U), V=str(V), carries=list(map(str, ks)),
                                      boundaries=list(map(str, ss)),
                                      crossed_growth_threshold=any(M*abs(k) > H for k in ks)))
            if H < B*B:
                need((U, V) == (0, 0), 'all affordable observed zeros are source-independent')
                pool.append(dict(H=str(H), coefficients=c))

        need([x['H_bits'] for x in primitive] == SAVED[item['code']]['primitive_norm_bits'], 'published primitive witness norms')
        need(all(x['crossed_growth_threshold'] for x in primitive), 'every published carry crosses its threshold')

        # Same-source bidirectional product-threshold counterexample.
        bidirectional = None
        for t in range(1, len(bits)-3):
            for j in range(t+1, len(bits)-2):
                if bits[t] != bits[j] or bits[t-1] == bits[j-1] or bits[t+1] == bits[j+1]:
                    continue
                h = [1]+[0]*(j-t-1)+[-1]
                c = multiply(h)
                zp = dot(c, Y[t-1:])
                zz = dot(c, Y[t:])
                zn = dot(c, Y[t+1:])
                sp, sn = dot(c, bits[t-1:]), dot(c, bits[t:])
                need(zz == 0 and zp != 0 and zn != 0, 'two-sided zero with nonzero carries')
                need(B*zz == A*zp+M*d*sp and B*zn == A*zz+M*d*sn, 'both recurrence directions')
                need(sp % (3**21) == 0 and sn % B == 0, 'separate prime divisibilities')
                need(sn % (B*3**21) != 0, 'no product divisibility on the forward boundary')
                need(sum(map(abs, c)) < B*3**21, 'zero lies below proposed product threshold')
                need(affine(bits, t, c) == (0, 0), 'honest source-independent scope of counterexample')
                bidirectional = dict(t=t, j=j, coefficients=c, previous_Z=str(zp),
                                     next_Z=str(zn), previous_boundary=str(sp), next_boundary=str(sn))
                break
            if bidirectional:
                break
        need(bidirectional is not None, 'native deciding bidirectional witness found')

        dictionaries = []
        for L in (1, 2, 4, 8, 16):
            blocks = [tuple(bits[i:i+L]) for i in range(0, len(bits)-L+1, L)]
            alphabet = sorted(set(blocks))
            translations = [M*d*sum(e*A**(L-1-i)*B**i for i, e in enumerate(word))
                            for word in alphabet]
            for i, word in enumerate(blocks):
                T = M*d*sum(e*A**(L-1-j)*B**j for j, e in enumerate(word))
                need(B**L*Y[(i+1)*L] == A**L*Y[i*L]+T, 'same-source block recurrence')
            rec = dict(L=L, observed_blocks=len(blocks), alphabet_size=len(alphabet))
            if len(alphabet) == 2:
                j = next(i for i in range(L) if alphabet[0][i] != alphabet[1][i])
                delta = translations[1]-translations[0]
                need(v2(delta) == 63*j, 'exact first-difference valuation')
                T = B**(L-j)
                K = (2*A**L+B**L-1)//B**L
                n = (T-1)//K
                need(n*K < T and (K+1)*B**L > 2*A**L, 'exact growing block parameters')
                # Do not construct 2**n: n itself may already have thousands of bits.
                # This conservative sufficient condition implies the count inequality.
                sufficient = n > 2*(n*K+1).bit_length()+(Y[0]+d+1).bit_length()
                rec.update(first_difference=j, effective_modulus=str(T), K=K, n=str(n),
                           hypothetical_infinite_count_sufficient=sufficient,
                           enough_actual_blocks=len(blocks) >= n*(n+1)//2+n)
            dictionaries.append(rec)
        overlap = []
        for w in (1, 2, 4, 8):
            last = {}
            witness = None
            for j in range(len(bits)-w+1):
                key = tuple(bits[j:j+w])
                if key in last:
                    i = last[key]
                    Z = Y[j]-Y[i]
                    need(Z > 0 and Z % B**w == 0, 'repeated window is a positive detecting form')
                    need(B**(w+j) < A**j*(Y[0]+d), 'same source pays the repeated-window form')
                    witness = dict(w=w, i=i, j=j, Z=str(Z), valuation=v2(Z))
                    break
                last[key] = j
            overlap.append(witness)
        out.append(dict(code=item['code'], source=source, Y0=str(Y[0]),
                        atom_numerator=4, atom_denominator=item['atom_denominator'],
                        all_available_primitive_lower=str(lower), lower_bits=lower.bit_length(),
                        short_zero_pool=pool, primitive_zero_pool=primitive, bidirectional=bidirectional,
                        dictionaries=dictionaries, repeated_windows=overlap))
        print('native', item['code'], 'primitive lower bits', lower.bit_length(),
              'short source-free zeros', len(pool), 'block alphabets',
              [(r['L'], r['alphabet_size']) for r in dictionaries],
              'primitive carry escape', [(r['H_bits'], r['crossed_growth_threshold']) for r in primitive], flush=True)
    return out


def small_controls():
    # This is a binary positive integer control for a DIFFERENT ratio, not native.
    values, eps = [1], []
    for _ in range(24):
        e = values[-1] % 2
        eps.append(e)
        values.append((3*values[-1]+e)//2)
    c = [2, -1]
    Z = [dot(c, values[i:i+2]) for i in range(24)]
    s = [dot(c, eps[i:i+2]) for i in range(23)]
    need(Z[0] == 0 and s[0] == 2 and Z[1] == 1, 'primitive zero starts a nonzero carry')
    need(2*c[0]+3*c[1] != 0 and 2 <= sum(map(abs, c)) < 2**2, 'primitive image in proposed norm band')
    need(all(2*Z[i+1] == 3*Z[i]+s[i] for i in range(23)), 'control carry recurrence')
    need(Z[-1] > 100, 'small zero-start carry need not remain bounded')
    # Consecutive geometric values also test the rational-root threshold.
    for n in range(2, 12):
        for K in range(1, 5):
            # Central coefficient is at least the average used in the proof.
            counts = [1]
            for _ in range(n):
                nxt = [0]*(len(counts)+K)
                for i, a in enumerate(counts):
                    for j in range(K+1):
                        nxt[i+j] += a
                counts = nxt
            need(max(counts)*(n*K+1) >= (K+1)**n, 'equal-coordinate-sum counting')
    return dict(label='binary coefficient control only: A=3, B=2, Md=1',
                values=values, eps=eps, coefficients=c, carries=Z, boundaries=s)


def block_first_tests():
    rows = []
    need(A**158 < B**159 and A**159 > B**160,
         'exact largest integer linear-window coefficient is 158')
    for L in range(2, 17):
        P, Q = A**L, B**L
        first = M*d*A**(L-1)
        last = M*d*B**(L-1)
        need(gcd(first, Q) == 1, 'early different blocks have full modulus')
        need(Q//gcd(last, Q) == B, 'late different blocks keep the old ceiling')
        need(B*last == M*d*Q, 'full dictionary has a nonzero carry at old coefficient cost')
        # Complementary Thue--Morse blocks exist at each dyadic scale.
        if L & (L-1) == 0:
            w = tuple(i.bit_count()%2 for i in range(L))
            v = tuple(1-e for e in w)
            delta = M*d*sum((f-e)*A**(L-1-i)*B**i for i, (e, f) in enumerate(zip(w, v)))
            need(v2(delta) == 0, 'complementary block difference is odd')
        rows.append(dict(L=L, full_dictionary_carry_mass=str(B),
                         first_difference_modulus_bits=Q.bit_length(), last_difference_modulus_bits=B.bit_length()))
    return rows


def run():
    balanced.m.CHECKER = CHECKER
    ROOT.mkdir(exist_ok=True)
    result = dict(native=native(), small_control=small_controls(), block_tests=block_first_tests())
    need(len(result['native']) == 4, 'all four complete original fixtures')
    (ROOT / 'propagation.json').write_text(json.dumps(result, indent=2)+'\n')
    return result

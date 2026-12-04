"""First tests for rational saturation, modular detection and paid offset repair.

The four native originals are the existing corpus fixtures, without expansion.
The cyclic and recurrence examples are binary algebra controls, not additional
native integer sources. Run at nice 10 under the one-GiB memory wrapper.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

from flint import fmpz_mat

OWNER = Path(__file__).resolve().parents[1]
ROOT = OWNER / 'output'
EVIDENCE = OWNER.parent
SAVED = json.loads((OWNER / 'assets/witnesses.json').read_text())['native']
sys.path[:0] = [str(EVIDENCE / 'windows/util'), str(EVIDENCE / 'arithmetic/util')]
from codewords import codes
import balanced
from tools import Checker

CHECKER = Checker(quiet=True)
balanced.m.CHECKER = CHECKER
sys.set_int_max_str_digits(0)
A, B, d = 3**40, 2**63, 3**19
M, c0 = A-B, 8*d+2**33
checks = 0


def need(ok, label):
    global checks
    checks += 1
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def rank_mod(rows, p):
    a = [[x % p for x in row] for row in rows]
    if not a:
        return 0
    rank = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = pow(a[rank][j], -1, p)
        a[rank] = [(x*q) % p for x in a[rank]]
        for i in range(rank+1, len(a)):
            q = a[i][j]
            a[i] = [(x-q*y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank


def signed_cofactors(rows):
    return [(-1)**i*int(fmpz_mat([row for k, row in enumerate(rows) if k != i]).det())
            for i in range(len(rows))]


def affine(bits, t, c):
    D = len(c)-1
    U = sum(x*A**i*B**(D-i) for i, x in enumerate(c))
    V = sum(x*sum(A**(i-1-j)*B**(D-i+j)*bits[t+j] for j in range(i))
            for i, x in enumerate(c))
    return U, V


def primitive(c):
    g = 0
    for x in c:
        g = gcd(g, x)
    need(g > 0, 'nonzero vector before primitive normalization')
    return [x//g for x in c]


def divide_affine(c):
    h = []
    previous = 0
    for x in c[:-1]:
        numerator = B*previous-x
        need(numerator % A == 0, 'exact integer affine division')
        previous = numerator//A
        h.append(previous)
    need(c[-1] == B*h[-1], 'last coefficient of affine division')
    return h


def overlap_zero_test(bits, Y, code):
    t, w, N = 1, 8, 16
    pool = SAVED[code]['gluing_seed_rows']
    need(len(pool) == 3 and all(len(c) == N for c in pool), 'retained three-row gluing domain')
    need(all(sum(c[i]*bits[t+i+j] for i in range(N)) == 0 for c in pool for j in range(w)), 'every gluing seed has its full contact')
    images = [affine(bits, t, c) for c in pool]
    zeros, pair_indices = [], []
    for i in range(len(pool)):
        for j in range(i+1, len(pool)):
            u, v = pool[i], pool[j]
            if images[i][0]*images[j][1] == images[i][1]*images[j][0]:
                continue
            Zu = sum(x*y for x, y in zip(u, Y[t:]))
            Zv = sum(x*y for x, y in zip(v, Y[t:]))
            c = primitive([Zv*x-Zu*y for x, y in zip(u, v)])
            if c in zeros or [-x for x in c] in zeros:
                continue
            U0, V0 = affine(bits, t, c)
            need(U0 != 0 and U0 % M == 0 and V0 == -(U0//M)*(Y[t]//d),
                 'source-dependent primitive zero')
            for shift in range(w+1):
                Uj, Vj = affine(bits, t+shift, c)
                need(sum(x*y for x, y in zip(c, Y[t+shift:])) == 0,
                     'same primitive zero persists through its contact interval')
                need(Uj == U0 and Vj == -(U0//M)*(Y[t+shift]//d),
                     'source line transports covariantly')
                if shift < w:
                    _, Vnext = affine(bits, t+shift+1, c)
                    need(B*Vnext == A*Vj-U0*bits[t+shift], 'overlap affine-image covariance')
            zeros.append(c)
            pair_indices.append((i, j))
            if len(zeros) == 2:
                break
        if len(zeros) == 2:
            break
    need(len(zeros) == 2, 'two independent actual zero relations for gluing test')
    c, e = zeros
    def trim_zero_ends(v):
        lo = next(i for i, x in enumerate(v) if x)
        hi = max(i for i, x in enumerate(v) if x)
        return v[lo:hi+1]
    cc, ee = trim_zero_ends(c), trim_zero_ends(e)
    need(cc != ee and cc != [-x for x in ee], 'native gluing inputs are not just monomial shifts')
    kc, ke = affine(bits, t, c)[0]//M, affine(bits, t, e)[0]//M
    g = gcd(kc, ke)
    combined = [(ke//g)*x-(kc//g)*y for x, y in zip(c, e)]
    need(any(combined) and affine(bits, t, combined) == (0, 0), 'reduced cross combination has zero affine image')
    h = divide_affine(combined)
    need(all(sum(x*bits[t+i+j] for i, x in enumerate(h)) == 0 for j in range(w+1)),
         'gluing plus deflation gains one contact order')
    Hc, He, Hh = [sum(map(abs, z)) for z in (c, e, h)]
    bound = (abs(ke)*Hc+abs(kc)*He)//g
    need(M*Hh <= sum(map(abs, combined)) <= bound, 'full gluing cost including quotient multipliers')
    hp = primitive(h)
    Hp = sum(map(abs, hp))
    need(Hp <= Hh, 'primitive content cancellation is paid before grading the output')
    need(all(sum(x*bits[t+i+j] for i, x in enumerate(hp)) == 0 for j in range(w+1)),
         'primitive normalization preserves exact contact')
    (i, j), (ii, k) = pair_indices
    need(i == ii, 'retained gluing is formed from three original short rows')
    u, v, z = pool[i], pool[j], pool[k]
    def determinant(a, b):
        return images[a][0]*images[b][1]-images[a][1]*images[b][0]
    plucker = [determinant(j, k)*x-determinant(i, k)*y+determinant(i, j)*zz
               for x, y, zz in zip(u, v, z)]
    need(any(plucker) and affine(bits, t, plucker) == (0, 0), 'three-row affine syzygy')
    direct = primitive(divide_affine(plucker))
    need(hp == direct or hp == [-x for x in direct],
         'large source-content cancellation is the source-independent three-row syzygy')
    Zh = sum(x*y for x, y in zip(hp, Y[t:]))
    need(Hh > 0, 'gluing result is nonzero as a coefficient vector')
    if Zh:
        need(Zh % B**(w+1) == 0, 'new detecting form has its claimed contact')
        need(B**(w+1+t+len(hp)-1) <= Hp*A**(t+len(hp)-1)*(Y[0]+d),
             'new detector still pays the original source')
    return dict(t=t, w=w, N=N, zero_relations=zeros, norms=[str(Hc), str(He)],
                norm_bits=[Hc.bit_length(), He.bit_length()], k=[str(kc), str(ke)],
                reduced_multipliers=[str(ke//g), str(kc//g)],
                multiplier_bits=[abs(ke//g).bit_length(), abs(kc//g).bit_length()],
                seed_rows=[u, v, z], source_cancellation_is_three_row_syzygy=True,
                glued_relation=hp, unnormalized_glued_norm_bits=Hh.bit_length(),
                glued_norm=str(Hp), glued_norm_bits=Hp.bit_length(),
                glued_image=list(map(str, affine(bits, t, hp))),
                glued_evaluation_zero=Zh == 0, source_adjusted_margin_positive=False)


def modular_control():
    word = [int(i in (0, 3, 4, 6)) for i in range(11)]
    rows = [[word[(i+j) % 11] for j in range(10)] for i in range(11)]
    aug = [row+[1] for row in rows]
    need(M % 89 == 0 and all(89 % k for k in range(2, 10)), '89 is a native prime')
    need(int(fmpz_mat(aug).det()) == -89, 'full rational rank, native-prime index 89')
    need(fmpz_mat(aug).rank() == 11 and rank_mod(aug, 89) == 10, 'exact rank distinction')
    affine = [((2**j-2**10+44) % 89)-44 for j in range(10)]
    constant = 2
    values = [sum(a*x for a, x in zip(affine, row))+constant for row in rows]
    need(all(v % 89 == 0 for v in values) and any(values), 'modular is not rational recurrence')
    c = signed_cofactors(rows)
    need(all(sum(c[i]*rows[i][j] for i in range(11)) == 0 for j in range(10)), 'cofactor contact')
    need(sum(c) == -89 and sum(abs(x) for x in c) == 643, 'exact native-prime cofactor cost')
    need(sum(c) % M != 0, 'one-prime failure does not block the complete native detector')
    return dict(scope='periodic binary matrix control only', word=word, determinant=-89,
                rational_rank=11, mod_89_rank=10, affine=affine, constant=constant,
                affine_values=values, cofactor_relation=c, cofactor_norm=643,
                cofactor_sum=-89)


def delayed_nonbinary_controls():
    out = []
    for p in (5, 10, 20):
        q = p+1
        D = p+q
        z = [int((j+1) % p == 0)+int((j+1) % q == 0) for j in range(p*q+D+1)]
        c = [0]*(D+1)
        for i, v in ((0, 1), (p, -1), (q, -1), (D, 1)):
            c[i] += v
        need(sum(map(abs, c)) == 4, 'constant-height recurrence')
        need(all(sum(c[k]*z[j+k] for k in range(D+1)) == 0
                 for j in range(len(z)-D)), 'two-clock recurrence')
        need(all(x in (0, 1) for x in z[:p*q-1]) and z[p*q-1] == 2,
             'first nonbinary output is quadratic in recurrence order')
        # Divide C by X-1: this lower-order recurrence kills both clocks.
        reduced = []
        running = 0
        for x in c[:-1]:
            running -= x
            reduced.append(running)
        need(all(sum(reduced[k]*z[j+k] for k in range(D)) == 0
                 for j in range(len(z)-D+1)), 'reduced homogeneous recurrence')
        N = p*q-p-q
        rows = [z[j:j+D]+[1] for j in range(N)]
        need(all(sum(reduced[k]*row[k] for k in range(D)) == 0 for row in rows),
             'binary augmented rank can remain deficient quadratically long')
        need(fmpz_mat(rows).rank() < D+1, 'exact deficient augmented rank')
        need(p*q-1 < D*(D+3)//2, 'no contradiction to symmetric-square closure')
        out.append(dict(scope='binary prefix algebra, not a native source', p=p, q=q,
                        degree=D, recurrence=c, binary_prefix=p*q-1,
                        deficient_window_width=D, deficient_window_count=N,
                        reduced_recurrence=reduced))
    return out


def native_tests():
    fixtures = json.loads((EVIDENCE / 'windows/assets/actual_sources.json').read_text())
    words = codes(640)
    out = []
    for item in fixtures:
        bits = words[item['code']][:item['L']]
        source = balanced.source_test(bits, replay=True)
        need(source == item['source'], 'same complete original, guards and companion')
        R = int(source['R'])
        Y = [int(item['Y0'])]
        for b in bits:
            numerator = A*Y[-1]+M*d*b
            need(numerator % B == 0, 'native integer pair')
            Y.append(numerator//B)
        need(Y[0]+d < 7*M*R, 'unchanged original source height')
        need(gcd(c0, M) == gcd(d, M) == 1, 'native source line is primitive')
        need(all(value % d == 0 for value in Y[1:]), 'integral source normalization after the first pair')
        need(int(item['atom_denominator']) == R*R, 'unchanged 4/R squared mass')
        selections = []
        t = 1
        for w in (2, 4, 8, 12):
            rows = [bits[t+i:t+i+w]+[1] for i in range(len(bits)-t-w+1)]
            chosen, positions = [], []
            first_rational = None
            for i, row in enumerate(rows):
                if first_rational is None and fmpz_mat(rows[:i+1]).rank() == w+1:
                    first_rational = i+1
                if rank_mod(chosen+[row], 89) > len(chosen):
                    chosen.append(row)
                    positions.append(i)
                if len(chosen) == w+1:
                    break
            rec = dict(w=w, t=t, first_rational_full=first_rational,
                       first_mod89_full=positions[-1]+1 if len(chosen) == w+1 else None)
            if len(chosen) == w+1:
                coeff = signed_cofactors([row[:-1] for row in chosen])
                H = sum(map(abs, coeff))
                D = positions[-1]
                Z = sum(x*Y[t+i] for i, x in zip(positions, coeff))
                need(all(sum(x*bits[t+i+j] for i, x in zip(positions, coeff)) == 0
                         for j in range(w)), 'selected actual window relation')
                need(sum(coeff) % 89 != 0, 'full modular minor detects through native residue')
                need(Z != 0 and Z % B**w == 0, 'actual nonzero integral form retains contact')
                need(abs(Z)*B**D <= H*A**D*(Y[t]+d), 'actual form height bound')
                need(B**(w+t+D) <= H*A**(t+D)*(Y[0]+d), 'full source cost has no positive margin')
                rec.update(positions=positions, coefficients=coeff, norm=H,
                           coefficient_sum=sum(coeff), final_position=D,
                           source_adjusted_margin_positive=False,
                           primitive_height_sufficient=M*Y[t] > d*H*(A**D-B**D))
            selections.append(rec)

        # Native instances of the new rational-rank inequality, with an exact
        # constant recurrence. No unobserved continuation is treated as actual.
        constant_certificates = []
        for t in range(len(bits)-1):
            if bits[t] != bits[t+1]:
                continue
            b = bits[t]
            N = 2
            while t+N < len(bits) and bits[t+N] == b:
                N += 1
            I = A*(A*Y[t]*(1-F(B, A))+M*d*b)
            need(I.denominator == 1 and I > 0 and I.numerator % B**N == 0,
                 'nonzero cleared rational-recurrence certificate')
            h_w = 2  # w=1
            need(B**N <= 2*A*h_w*(A*Y[t]+M*d), 'rational-span source bound')
            constant_certificates.append(dict(t=t, digit=b, N=N, I=str(I.numerator)))
            if len(constant_certificates) == 2:
                break
        need(bool(constant_certificates), 'at least one actual rational-closure first test')
        overlap = overlap_zero_test(bits, Y, item['code'])
        need(overlap['glued_norm_bits'] == SAVED[item['code']]['gluing_norm_bits'], 'published primitive gluing norm')
        need(overlap['norm_bits'] == SAVED[item['code']]['gluing_input_norm_bits'], 'published gluing input costs')
        need(overlap['multiplier_bits'] == SAVED[item['code']]['gluing_multiplier_bits'], 'published quotient multiplier costs')
        need(overlap['unnormalized_glued_norm_bits'] == SAVED[item['code']]['gluing_before_content_bits'], 'published coefficient content cost')
        need(not overlap['glued_evaluation_zero'], 'published native gluing output detects')
        need([{k: x[k] for k in ('w', 'norm', 'final_position', 'coefficient_sum')} for x in selections] == SAVED[item['code']]['modular_selections'], 'published modular cofactor panel')
        out.append(dict(code=item['code'], source=source, Y0=str(Y[0]),
                        atom_numerator=4, atom_denominator=str(R*R),
                        selections=selections, constant_certificates=constant_certificates,
                        overlap_gluing=overlap))
    return out


def shift_cost_control():
    need(d*A**39*(A**39-B**39) < M*B**78, 'width 39 is below the exact incompatibility threshold')
    need(d*A**40*(A**40-B**40) > M*B**80, 'width 40 is beyond the exact threshold')
    for w in (40, 41, 64, 128):
        for D in (w, 2*w-1):
            need(d*A**D*(A**D-B**D) > M*B**(w+D),
                 'primitive height sufficiency and paid divisibility are incompatible')
    return dict(first_incompatible_width=40, scope='sufficient height test with D >= w; not all detectors')


def enlarged_gluing_control():
    y = 1
    Y, digits = [M*y+c0], []
    for _ in range(32):
        epsilon = (-(A*y+c0)*pow(d, -1, B)) % B
        numerator = A*y+c0+d*epsilon
        need(numerator % B == 0, 'enlarged-alphabet native-constant recurrence')
        y = numerator//B
        digits.append(epsilon)
        Y.append(M*y+c0)
    t, w, N = 1, 8, 16
    c = [1, 0, -1, -1, 1]+[0]*11
    e = [0]+c[:-1]
    for h in (c, e):
        need(all(sum(x*digits[t+i+j] for i, x in enumerate(h)) == 0 for j in range(w)),
             'both cheap enlarged-alphabet forms have exact contact')
        U, V = affine(digits, t, h)
        need(U != 0 and U % M == 0 and V == -(U//M)*(Y[t]//d),
             'both cheap enlarged-alphabet forms lie on the nonzero source line')
        need(sum(x*y for x, y in zip(h, Y[t:])) == 0, 'both enlarged forms evaluate to zero')
    kc, ke = affine(digits, t, c)[0]//M, affine(digits, t, e)[0]//M
    g = gcd(kc, ke)
    h = primitive(divide_affine([(ke//g)*x-(kc//g)*z for x, z in zip(c, e)]))
    need(h == c[:-1] or h == [-x for x in c[:-1]], 'shift gluing returns the same polynomial')
    need(sum(map(abs, h)) == 4 and sum(x*y for x, y in zip(h, Y[t:])) == 0,
         'primitive content cancellation does not ensure source-line escape')
    need(affine(digits, t, h) != (0, 0), 'enlarged output remains primitive in affine image')
    need(all(sum(x*digits[t+i+j] for i, x in enumerate(h)) == 0 for j in range(w+1)),
         'the ninth contact was already present in the shifted input')
    base = c[:5]
    first_boundary = next(j for j in range(len(digits)-t-4)
                          if sum(x*digits[t+i+j] for i, x in enumerate(base)))
    first_value = next(j for j in range(len(Y)-t-4)
                       if sum(x*Y[t+i+j] for i, x in enumerate(base)))
    need(first_boundary == 9 and first_value == 10, 'finite contact scope is exact')
    cap = Y[0]+d*(B-1)
    need(all((value+d*(B-1))*B**i <= A**i*cap for i, value in enumerate(Y)),
         'enlarged alphabet uses its full correct source cap')
    return dict(scope='same constants and congruence, enlarged alphabet; not a native original',
                initial_y=1, t=t, w=w, c=c, shifted=e, result=h,
                input_norms=[4, 4], result_norm=4, result_evaluation_zero=True,
                result_affine_image_nonzero=True, first_nonzero_boundary=first_boundary,
                first_nonzero_value=first_value, correct_source_cap=str(cap))



def run():
    balanced.m.CHECKER = CHECKER
    ROOT.mkdir(exist_ok=True)
    result = dict(modular_control=modular_control(), delayed_binary=delayed_nonbinary_controls(),
                  native=native_tests(), shifted_height=shift_cost_control(),
                  enlarged_gluing=enlarged_gluing_control())
    need(len(result['native']) == 4, 'all four original gluing fixtures')
    (ROOT / 'rank_and_gluing.json').write_text(json.dumps(result, indent=2)+'\n')
    return result

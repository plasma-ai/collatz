"""Full-cofactor input credit versus whole unchanged-source completion.

The summable input switch correction is proved directly. It is deliberately
not substituted for the source's positive completion deposits or full D.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

# Exact ninth-power price ratios in these bounded fixtures exceed Python's
# decimal display default; the memory wrapper still bounds the process.
sys.set_int_max_str_digits(0)


def need(c, msg):
    if not c:
        raise RuntimeError(msg)


def v2(n):
    need(n != 0, 'valuation of zero')
    return (n & -n).bit_length()-1


def v3(n):
    a = 0
    while n and n % 3 == 0:
        a += 1
        n //= 3
    return a


def T(n, q=3, c=1):
    return (q*n+c)//2 if n & 1 else n//2


def J(n):
    d = v2(n+1)
    return ((n+1) >> d)**9 << d


def fullD(n):
    y, D = n, 0
    for t in range(15*(n+1).bit_length()+1):
        D = max(D, 3*v2(y+1)-2*t)
        y = T(y)
    return D


ALPH = {
    'B9/8': (9, 8, (4, 6), ('110', '101'), 2, 26, 30),
    'GE_bin': (243, 128, (172, 136), ('1101110', '1110110'), 88, 40, 4772),
    'B2187/2048': (2187, 2048, (2224, 2352), ('11110111000', '11110110100'), 276, 1648, 231296),
}


def follow(z0, P, Q, cs, words, max_blocks=100000):
    z = z0
    d, B = P-Q, cs[1]-cs[0]
    b, v = v2(Q), v2(B)
    g = F(P, Q)
    labels = [i for i in (0, 1) if (P*z+cs[i]) % Q == 0]
    if not labels:
        return dict(blocks=0, rows=[], code='', correction_sum='0')
    need(len(labels) == 1, 'one original label')
    i = labels[0]
    rows, blocks, code = [], 0, ''
    correction_sum, product = F(0), F(1)
    bound = F(abs(B)*Q, d*d*z0)
    while blocks < max_blocks:
        A = d*z+cs[i]
        V = v2(A)
        ell, rem = divmod(V, b)
        need(ell >= 1, 'whole ordinary run')
        u = A >> V
        need((2**V*u-cs[i]) % d == 0, 'complete odd-denominator original guard')
        start_z = z
        for _ in range(ell):
            n = z-1
            for bit in words[i]:
                need(n & 1 == int(bit), 'literal native parity word')
                n = T(n)
            nz = (P*z+cs[i])//Q
            need(n+1 == nz, 'native shifted block identity')
            z = nz
            blocks += 1
            code += str(i)
        need(d*z+cs[i] == P**ell*2**rem*u, 'primitive full run')
        if rem != v:
            rows.append(dict(label=i, ell=ell, u=str(u), remainder=rem, exit='wrong remainder'))
            break
        delta = (cs[1-i]-cs[i])//2**v
        term = F(delta, P**ell*u)
        input_bound = F(abs(B), d*z0)/g**blocks
        need(abs(term) <= input_bound, 'one full-cofactor reciprocal correction bound')
        correction_sum += abs(term)
        product *= 1+term
        need(product > 0 and correction_sum <= bound, 'entire input correction sum')
        Anext = P**ell*u+delta
        need(d*z+cs[1-i] == 2**v*Anext, 'both switched affine coordinates')
        # This includes a next run with a wrong final remainder; do not
        # relabel it as immediate exit or refresh its original lift.
        nv = v2(Anext)
        next_u = Anext >> nv
        if P == 243:
            need(v3(next_u) == 2, 'exact native ternary cofactor cancellation')
        rows.append(dict(label=i, ell=ell, u=str(u), delta=delta,
                         reciprocal_term=str(term), next_valuation=nv+v,
                         next_u=str(next_u), original_start=str(start_z)))
        if nv+v < b:
            break
        i = 1-i
    else:
        raise RuntimeError('unresolved finite follow cap')
    return dict(blocks=blocks, rows=rows, code=code, correction_sum=str(correction_sum),
                correction_bound=str(bound), product=str(product), end=str(z))


def source_bank(Z, words, code, ks=(1, 2, 3, 4, 8, 16)):
    n = Z-1
    d = v2(Z)
    h, q = 2**d, Z >> d
    minimum_ternary_guard = q % 3 != 0
    wy = ''.join(words[int(i)] for i in code)
    y = n
    first_floor_failure = None
    for t, j in enumerate(wy):
        need(y & 1 == int(j), 'input complete binary guard')
        if J(y) < J(n) and first_floor_failure is None:
            first_floor_failure = t
        y = T(y)
    if J(y) < J(n) and first_floor_failure is None:
        first_floor_failure = len(wy)
    rows = []
    for k in ks:
        need(2**k < q**9, 'whole original price')
        m = 2**k*h-1
        x, G, C = m, F(1), F(m+1)
        observed = []
        first_cycle = None
        # k is included, never silently replaced by a new source origin.
        for clock in range(k+len(wy)):
            i = x & 1
            if clock < k:
                need(i == 1, 'actual initial source clock offset')
            G *= F(3 if i else 1, 2)
            x = T(x)
            if not i:
                C += 1/(2*G)
            need(F(x+1, 1)/G == C, 'all original native positive deposits')
            if x in (1, 2) and first_cycle is None:
                first_cycle = clock+1
            if clock+1 in (k, k+len(wy)):
                observed.append(dict(clock=clock+1, value=x, completion=str(C), gain=str(G)))
        Gi = F(3**wy.count('1'), 2**len(wy))
        multiplier = Gi/G
        ratio = C**9/F(2**(8*(d+k))*J(n))
        # Exact slope from paired x0 to input: input/source gain orientation.
        a = F(q, 3**k)*Gi/(G/F(3, 2)**k)
        bcarry = F(y)-a*x
        rows.append(dict(k=k, original=m, original_depth=d+k, source_clock=k+len(wy),
                         first_cycle_clock=first_cycle, current_source=x,
                         whole_completion=str(C), whole_completion_credit_ratio=str(ratio),
                         original_price_ratio=str(F(2**k, q**9)),
                         input_over_original_source_gain=str(multiplier),
                         affine_a=str(a), affine_b=str(bcarry),
                         primitive_denominator=max(a.denominator, bcarry.denominator),
                         complete_source_D=fullD(x), checkpoints=observed))
    return dict(input=str(n), shifted_input_bits=Z.bit_length(), input_depth=d,
                input_full_D=fullD(n), input_head=len(wy),
                first_forward_floor_failure=first_floor_failure,
                minimum_ternary_guard=minimum_ternary_guard,
                original_mod3=n % 3, original_shifted_v3=v3(Z), bank=rows)


out = {}
for name, (P, Q, cs, words, N0, K, A) in ALPH.items():
    d = P-Q
    family = []
    for multiple in (1, 2, 4):
        N = N0*multiple
        Z = (A*Q**N-cs[0])//d
        need(d*Z == A*Q**N-cs[0], 'fixed-cofactor full original integrality')
        rr = follow(Z, P, Q, cs, words)
        need(rr['rows'][0]['ell'] == N and int(rr['rows'][0]['u']) == A//2**v2(A),
             'same first cofactor, changed ordinary original')
        # Keep only the prescribed GE bank; B9/B2187 remain independently
        # tested input arithmetic and are not asserted covered by this bank.
        if name == 'GE_bin':
            rr['original_bank'] = source_bank(Z, words, rr['code'])
        family.append(dict(N=N, original=str(Z), data=rr))
        print(name, 'N', N, 'blocks', rr['blocks'], 'switches', len(rr['rows']),
              'input correction bound passed', flush=True)
    out[name] = family

P, Q, cs, words, *_ = ALPH['GE_bin']
Z = 1990154519345679494715849384
rr = follow(Z, P, Q, cs, words)
rr['original_bank'] = source_bank(Z, words, rr['code'])
out['GE_prescribed'] = dict(original=str(Z), data=rr)
print('GE prescribed', rr['blocks'], 'blocks, full input D', rr['original_bank']['input_full_D'],
      'floor failure', rr['original_bank']['first_forward_floor_failure'], flush=True)

retained = json.loads((Path(__file__).resolve().parents[3] / 'run_clearing/evidence/assets/original_bank.json').read_text())
retained_code = '0'*retained['k']+'1'*retained['h']
retained_code += ''.join(str(j % 2)*r for j, r in enumerate(retained['seq']))+'0'
out['retained_736_bit_cofactor_bank'] = source_bank(int(retained['input_z']), ('110', '101'), retained_code)
print('retained 736-bit original', out['retained_736_bit_cofactor_bank']['input_head'],
      'native steps, full input D', out['retained_736_bit_cofactor_bank']['input_full_D'],
      'floor failure', out['retained_736_bit_cofactor_bank']['first_forward_floor_failure'], flush=True)

controls = []
for q, c, starts in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
    for n in starts:
        x, cyc = n, []
        while x not in cyc:
            cyc.append(x)
            x = T(x, q, c)
        need(x == n, 'native control cycle retained')
        controls.append(dict(multiplier=q, additive=c, original=n, cycle=cyc))
out['native_controls'] = controls
Path(sys.argv[1]).write_text(json.dumps(out, indent=1)+'\n')

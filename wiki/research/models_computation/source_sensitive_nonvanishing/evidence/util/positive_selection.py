"""Explicit quadratic-width obstruction to nonnegative window selection.

The proof is algebraic. Each tested parameter separately has one complete
native original; the family does not supply one infinite ordinary source.
The same original also tests the cheap signed repair beyond its sole defect.
"""
from checks import require

import math

from flint import fmpz_mat

from carries import source
from quotient_lifts import original_form, weighted
from fixtures import history



def one(a):
    require(a >= 8 and a % 2 == 0, 'positive_selection: a >= 8 and a % 2 == 0')
    b, L, B = a+1, 2*a+1, a*(a+1)
    defect, T = 2*L, B-L
    u = [0]*B
    for j in range(b):
        for k in range(a):
            n = a*j+b*k
            if n < B:
                u[n] += 1
    require(all((x in (0, 1) for x in u)) and u[defect] == 1, 'positive_selection: all((x in (0, 1) for x in u)) and u[defect] == 1')
    word = u[:]
    word[defect] = 0

    # F0=(X^b-1)(1+...+X^(a-1)); F0(S)u=1.
    f0 = [-int(i<a)+int(b<=i<L) for i in range(L)]
    base_values = [sum(f0[j]*u[i+j] for j in range(L)) for i in range(T+1)]
    require(set(base_values) == {1}, 'positive_selection: set(base_values) == {1}')
    values = [sum(f0[j]*word[i+j] for j in range(L)) for i in range(T+1)]
    zero_starts = [i for i,v in enumerate(values) if v == 0]
    require(zero_starts == list(range(L + 1, L + a + 1)), 'positive_selection: zero_starts == list(range(L + 1, L + a + 1))')
    require(set(values) <= {0, 1, 2}, 'positive_selection: set(values) <= {0, 1, 2}')

    # I={b-a,...,b-1}; k -> k-2a (mod b) is one b-cycle.
    # H_k is minus the distance to the complement of I.
    I = set(range(b-a,b))
    H = []
    for k in range(b):
        cur, length = k, 0
        while cur in I:
            cur = (cur-2*a) % b
            length += 1
            require(length <= a, 'positive_selection: length <= a')
        H.append(-length)
    require(all((H[(k - 2 * a) % b] - H[k] == 1 for k in I)), 'positive_selection: all((H[(k - 2 * a) % b] - H[k] == 1 for k in I))')
    G = [(H[i-a] if a<=i<a+b else 0)-(H[i] if i<b else 0)
         for i in range(L)]
    require(sum(G) == 0, 'positive_selection: sum(G) == 0')
    gv = [sum(G[j]*word[i+j] for j in range(L)) for i in range(T+1)]
    require(all((gv[i] == 1 for i in zero_starts)), 'positive_selection: all((gv[i] == 1 for i in zero_starts))')
    M = 2*sum(map(abs,H))+1
    F = [M*x+y for x,y in zip(f0,G)]
    require(sum(F) == 0 and sum(map(abs, G)) < M, 'positive_selection: sum(F) == 0 and sum(map(abs, G)) < M')
    margins = [sum(F[j]*word[i+j] for j in range(L)) for i in range(T+1)]
    require(min(margins) > 0, 'positive_selection: min(margins) > 0')
    # F=(X-1)V makes the linear potential on (L-1)-windows strictly
    # increase. The windows at every available start must be distinct.
    windows = [tuple(word[i:i+L-1]) for i in range(T+2)]
    require(len(set(windows)) == len(windows), 'positive_selection: len(set(windows)) == len(windows)')
    # If Gamma had a nonzero nonnegative c, then
    # 0=sum_j F_j * constant = sum_i c_i*margins_i >0.

    base_D = int(fmpz_mat([[u[i+j] for i in range(L)]
                          for j in range(L)]).det())
    D = int(fmpz_mat([[word[i+j] for i in range(L+1)]
                     for j in range(L+1)]).det())
    require(base_D != 0 and D == -base_D, 'positive_selection: base_D != 0 and D == -base_D')
    complement_D = int(fmpz_mat([[1-word[i+j] for i in range(L+1)]
                                for j in range(L+1)]).det())
    require(complement_D != 0, 'positive_selection: complement_D != 0')
    t0, ys, root, older = source(word)
    full_digits = older+[9-e for e in word]
    full_depth = len(full_digits)
    switches = sum(x != y for x,y in zip(full_digits,full_digits[1:]))
    endpoint_t = (ys[-1]+9)//115
    clock = (endpoint_t**100).bit_length()-200*full_depth+105*switches
    require(history(endpoint_t) == (full_depth, switches, root),
            'positive family clock includes the complete unique inverse history')

    # The original denominator already fits the L columns before the defect.
    initial_c = [0]*(L+1)
    initial_c[0] = initial_c[L] = 1
    initial_c[a] = initial_c[b] = -1
    require(all((sum((initial_c[i] * word[i + j] for i in range(L + 1))) == 0 for j in range(L))), 'positive_selection: all((sum((initial_c[i] * word[i + j] for i in range(L + 1))) == 0 for j in range(L)))')
    initial_N = sum(initial_c[i]*ys[i] for i in range(L+1))
    require(initial_N > 0 and initial_N % 128 ** L == 0, 'positive_selection: initial_N > 0 and initial_N % 128 ** L == 0')
    initial_H = weighted(initial_c)
    require(initial_H <= 64 ** L, 'positive_selection: initial_H <= 64 ** L')
    initial_original = original_form(initial_c,word,ys,t0,L)

    # Signed repair: shift the original denominator past the defect.
    start = defect+1
    h = start+L
    require(h < B, 'positive_selection: h < B')
    c = [0]*(h+1)
    c[start] = c[h] = 1
    c[start+a] = c[start+b] = -1
    J = B-h
    require(all((sum((c[i] * word[i + j] for i in range(h + 1))) == 0 for j in range(J))), 'positive_selection: all((sum((c[i] * word[i + j] for i in range(h + 1))) == 0 for j in range(J)))')
    N = sum(c[i]*ys[i] for i in range(h+1))
    require(N > 0 and N % 128 ** J == 0, 'positive_selection: N > 0 and N % 128 ** J == 0')
    height = weighted(c)
    require(128 ** J <= (ys[0] + 1) * height, 'positive_selection: 128 ** J <= (ys[0] + 1) * height')
    original = original_form(c,word,ys,t0,J)
    row = dict(a=a,b=b,L=L,B=B,T=T,T_over_L=T/L,defect=defect,
               word=''.join(map(str,word)),H=H,M=M,separator=F,
               minimum_margin=min(margins), maximum_margin=max(margins),
               distinct_short_windows=len(windows),
               finite_noncollision_n_range=[L-1,2*B//17],
               normal_determinant=str(D),complement_normal_determinant=str(complement_D),
               t0=str(t0),y0=str(ys[0]),
               inverse_root=str(root),older_digits=older,
               full_inverse_depth=full_depth,switches=switches,endpoint_Rstar=clock,
               source_bits=ys[0].bit_length(),
               initial_signed_repair=dict(degree=L,residual_length=L,
                                          signed_mass=2,Q64=True,
                                          log2_H=math.log2(float(initial_H)),
                                          original=initial_original),
               signed_repair=dict(degree=h,residual_length=J,signed_mass=2,
                                  log2_H=math.log2(float(height)),
                                  source_lower_bits=7*J-math.log2(float(height)),
                                  original=original))
    print({k:row[k] for k in ('a','b','L','B','T','T_over_L',
                             'minimum_margin','normal_determinant','source_bits')},flush=True)
    return row


def small_certificate():
    # Exact witness retained from a numerical discovery; no LP is a premise.
    word = [int(c) for c in '100001001001011000110100101101101110']
    alpha = [-24, -30, -37, -26, -15, 2, 20, 26, 33, 39, 29]
    L, T = 12, 24
    margins = [sum(alpha[j-1]*(word[i+j]-word[i]) for j in range(1,L))
               for i in range(T+1)]
    determinant = int(fmpz_mat([[word[i+j] for j in range(L+1)]
                              for i in range(L+1)]).det())
    require(determinant == 36 and min(margins) == 1, 'positive_selection: determinant == 36 and min(margins) == 1')
    t0, ys, root, older = source(word)
    require(t0 == root == 3295957740108638407059456002653538275273504514313104182186373408189752586840, 'positive_selection: t0 == root == 3295957740108638407059456002653538275273504514313104182186373408189752586840')
    require(older == [], 'positive_selection: older == []')
    return dict(word=''.join(map(str,word)), L=L, T=T, alpha=alpha,
                determinant=determinant, margins=margins, t0=str(t0),
                endpoints_y=list(map(str,ys)))


def main():
    out = [one(a) for a in (8,12,20,32,40,64)]
    return dict(fixed=small_certificate(), family=out)

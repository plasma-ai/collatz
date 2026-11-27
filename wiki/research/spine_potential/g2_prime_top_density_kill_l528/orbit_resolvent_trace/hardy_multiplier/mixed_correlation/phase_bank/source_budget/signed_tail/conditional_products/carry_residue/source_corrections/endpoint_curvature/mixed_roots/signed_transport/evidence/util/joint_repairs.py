"""Exact first tests: compatible root banks, native transfer, source height.

Exact assertions are explicit guards and remain active under python -O.
Root evaluations test finite identities, not Haar integrals or mass bounds.
No search here substitutes a new integer for an original-source estimate.
"""

from fractions import Fraction as Q

import sympy as S


def require(ok, message):
    if not ok:
        raise ValueError(message)


def native(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def orbit(n, length, a=3, c=1):
    xs = []
    for _ in range(length):
        xs.append(n)
        n = native(n, a, c)
    return xs


def cyclic(m, u):
    C = S.zeros(m)
    for j in range(m - 1):
        C[j + 1, j] = 1
    C[0, m - 1] = u
    require((C.H * C - S.eye(m)).applyfunc(S.simplify) == S.zeros(m),
            "unitary finite cover")
    return C


def power(C, u, k):
    q, r = divmod(k, C.rows)
    return S.sympify(u)**q * C**r


def bank_gram(xs, p, C, u):
    m = C.rows
    N = len(xs)
    cs = [(2 * N + 1) * S.eye(m)]
    for ell in range(1, p + 1):
        cl = S.zeros(m)
        if ell < N:
            cl += (N - ell) * S.eye(m)
            for t in range(N - ell):
                cl += power(C, u, xs[t + ell] - xs[t])
        cs.append(cl)
    return S.BlockMatrix([
        [cs[i-j] if i >= j else cs[j-i].H for j in range(p+1)]
        for i in range(p+1)
    ]).as_explicit()


def bank_fit(G, m):
    lower = -G[m:, m:].inv() * G[m:, :m]
    H = S.eye(m).col_join(lower)
    E = H.H * G * H
    require(E == G[:m, :m] - G[:m, m:] * G[m:, m:].inv() * G[m:, :m],
            "complete bank Schur complement")
    require(S.factor(E.det() * G[m:, m:].det() - G.det()) == 0,
            "block Schur determinant ratio")
    return E, H


def scalar_epsilon(xs, p, root):
    N = len(xs)
    cs = [S.Integer(2 * N + 1)]
    for ell in range(1, p + 1):
        cs.append(S.expand(N-ell + sum(root**((xs[t+ell]-xs[t]) % 4)
                                      for t in range(N-ell)))
                  if ell < N else S.Integer(0))
    G = S.Matrix(p+1, p+1,
                 lambda i,j: cs[i-j] if i >= j else S.conjugate(cs[j-i]))
    return S.factor(G.det() / G[1:, 1:].det())


def compatible_bank_tests():
    C = cyclic(4, S.Integer(1))
    p = 2
    rows = []
    cases = [
        ("cycle1", 1, 12, 3, 1), ("source4", 4, 12, 3, 1),
        ("source19", 19, 10, 3, 1),
        ("source27_cut4", 27, 4, 3, 1), ("source27_cut6", 27, 6, 3, 1),
        ("ge_bin_complete", 61570880603, 42, 3, 1),
        ("three_step_complete", 106603, 24, 3, 1),
        ("eleven_step_complete", 924287004271, 44, 3, 1),
        ("signed_cycle5", 5, 12, 3, -1),
        ("native_five7", 7, 42, 5, 1),
    ]
    for label, n, N, a, c in cases:
        xs = orbit(n, N+1, a, c)
        G_old = bank_gram(xs[:N], p, C, 1)
        G_shift = bank_gram(xs[1:], p, C, 1)
        G_new = bank_gram(xs, p, C, 1)
        E_old, H_old = bank_fit(G_old, 4)
        E_shift, H_shift = bank_fit(G_shift, 4)
        E_new, H_new = bank_fit(G_new, 4)
        for E, H in ((E_old,H_old), (E_shift,H_shift), (E_new,H_new)):
            require(E*C == C*E, "Schur error belongs to scalar cover algebra")
            for k in range(p+1):
                block = H[4*k:4*(k+1), :]
                require(block*C == C*block, "optimizer is scalar-compatible")
        Qhead = G_new - G_shift
        qc = [2*S.eye(4)] + [S.eye(4) + power(C, 1, xs[ell]-n)
                                  for ell in range(1, p+1)]
        expected = S.BlockMatrix([
            [qc[i-j] if i >= j else qc[j-i].H for j in range(p+1)]
            for i in range(p+1)
        ]).as_explicit()
        require(Qhead == expected, "source head retained in every block")
        residual = (G_new * H_shift)[4:, :]
        refund = residual.H * G_new[4:,4:].inv() * residual
        require(E_new == E_shift + H_shift.H*Qhead*H_shift - refund,
                "new complete weighted inverse in block refund")
        products = []
        for states, E in ((xs[:N],E_old), (xs[1:],E_shift), (xs,E_new)):
            prod = S.prod(scalar_epsilon(states,p,root)
                          for root in (1,S.I,-1,-S.I))
            require(S.factor(E.det()-prod) == 0, "root product equals bank determinant")
            products.append(str(prod))
        rows.append(dict(label=label, N=N, bank_size=4, prediction_order=p,
                         epsilon_det_old_shift_new=products,
                         refund_trace=str(S.trace(refund))))

    # The source19 mixed endpoints must stay distinct after reset.
    require(power(C,1,22-19) == power(C,1,20-17), "old displacement coincidence")
    require(power(C,1,native(22)-native(19)) != power(C,1,native(20)-native(17)),
            "both native mixed endpoint evaluations remain")

    # Keep the M=32 complementary row symbolically, beyond roots that alias it.
    v = (S.Integer(3) + 4*S.I)/5
    Cv = cyclic(4, v)
    row = power(Cv,v,87) - power(Cv,v,119)
    require((row - v**21 * Cv**3 * (1-v**8)).applyfunc(S.simplify) == S.zeros(4),
            "M32 complementary row on cover")
    require(row != S.zeros(4), "complementary row was not discarded at roots")

    for label,n,period,a,c,limit in (("cycle1",1,2,3,1,10),
                                    ("signed_cycle5",5,3,3,-1,14)):
        for N in range(1,25):
            xs = orbit(n,N,a,c)
            G = bank_gram(xs, period, C, 1)
            h = S.eye(4).col_join(S.zeros(4*(period-1),4)).col_join(-S.eye(4))
            E = h.H*G*h
            require(E == (2+4*min(N,period))*S.eye(4), "complete cycle filter")
            require(2+4*min(N,period) <= limit, "cycle bank paid")
    xs = orbit(4,12)
    G = bank_gram(xs,2,C,1)
    h = S.eye(4).col_join(S.zeros(4)).col_join(-S.eye(4))
    E = h.H*G*h
    require(E == 12*S.eye(4) - C**3 - C, "source4 coupled filter")
    require(S.trace(E)/4 == 12, "source4 spatial mean bound, not pointwise bound")
    return dict(cases=rows, source4_mean_filter_energy=12,
                source27_complement="v^21 C_4(v)^3 (1-v^8)",
                scope="Exact finite cover identities; no Haar mass estimate.")


def contraction_tests():
    # In sum sqrt(x)|f_x|^2, the exact squared row norm of R/sqrt(2)
    # is one half of the sum of output/input weight ratios.
    r3 = (S.sqrt(2)+S.sqrt(6))/4
    r5 = (S.sqrt(2)+S.sqrt(10))/4
    require(S.simplify(1-r3**2).is_positive, "ternary limiting contraction")
    require(S.simplify(r5**2-1).is_positive, "quinary limiting obstruction")
    k5 = (S.sqrt(S.Rational(1,2)) + S.sqrt(S.Rational(5,3)))/2
    require(S.simplify(1-k5).is_positive, "ternary full preimage row y=5 contracts")
    for y in range(5,500):
        if y % 3 == 2:
            require(Q(3*y,2*y-1) <= Q(5,3), "all later ternary collision rows bounded")
    # A finite adjustment removes the exceptional low output rather than
    # discarding it. Set w(2)=1 and keep w(x)=sqrt(x) elsewhere.
    require(Q(1,2) < k5 and Q(3,4) < k5, "complete low rows after w(2)=1")
    require(native(3) == 5 and Q(5,3) > 1, "unnormalized native single source expands")
    # Native signed cycle is not ruled out: normalized R sends each basis
    # vector to a successor /sqrt(2), not to a successor without this loss.
    require(orbit(5,4,3,-1) == [5,7,10,5], "signed positive cycle kept")
    G = 3*S.eye(2)
    merge = S.Matrix([[1,1],[1,-1]])
    merged = merge*G*merge.T
    require(merged == 6*S.eye(2), "complete constant-density merge has cost two")
    require(merged[0,1] == 0, "no hidden complementary refund at this input")
    return dict(ternary_limit_squared_norm=str(r3),
                ternary_output_ge5_squared_norm_bound=str(k5),
                quinary_limit_squared_norm=str(r5),
                global_ternary_weight="w(2)=1, w(x)=sqrt(x) for x!=2",
                adjusted_low_row_squared_norms=["1/2", "3/4"],
                unnormalized_source3_squared_norm="sqrt(5/3)>1",
                lost_coefficient="2^(-t/2) on the t-th iterate",
                complete_density_merge=dict(old_diagonal=3,physical_sum_energy=6,refund=0))


def realize_word(p,q,c,bits):
    length = len(bits)
    B = sum((c+e)*p**(length-1-i)*q**i for i,e in enumerate(bits))
    modulus = q**length
    g = (-B*pow(p**length,-1,modulus)) % modulus
    if not g:
        g = modulus
    values = [g]
    for e in bits:
        require((p*g+c+e)%q == 0, "exact finite word recurrence")
        h = (p*g+c+e)//q
        require(h>g>0, "positive strictly expanding block states")
        values.append(h)
        g=h
    return values


def repeated_word_checks(p,q,c,bits,gs):
    r = Q(p,q)
    upper_digit = c+1
    # All three native dictionaries have c in {0,-9}; hence adding A
    # to g makes h_(j+1)<=r*h_j with A>=0.
    A = Q(max(upper_digit,0),p-q)
    h0 = gs[0]+A
    count=0
    for i in range(len(bits)):
        for j in range(i+1,len(bits)):
            for k in range(1,len(bits)-j+1):
                if bits[i:i+k] != bits[j:j+k]:
                    break
                d=gs[j]-gs[i]
                require(d>0 and d % (q**k) == 0, "repeated word exact divisor")
                require(q**k <= d <= (r**j-r**i)*h0,
                        "same-source height bound")
                # The simpler bound used in the proof follows directly
                # from g_j<=h0*r^j and g_i>0, without monotonic error terms.
                require(q**k < h0*r**j, "repeated block cannot exceed source height")
                count+=1
    return count


def height_tests():
    cases=[("nine_eighths",9,8,0),
           ("eleven_step",2187,2048,0),
           ("ge_offset",243,128,-9)]
    # Thue-Morse's block at 3*2^m equals its prefix of length 2^m.
    # Each finite word has a fresh source here; none is passed off as
    # one source satisfying arbitrarily many of these prefixes.
    out=[]
    for name,p,q,c in cases:
        require(p**128 > q**129, "all three growth slopes exceed 1/128")
        rows=[]
        for m in range(0,5):
            k=2**m
            bits=[j.bit_count()%2 for j in range(4*k)]
            require(bits[:k] == bits[3*k:4*k], "Thue-Morse repeated prefix")
            gs=realize_word(p,q,c,bits)
            require((gs[3*k]-gs[0]) % q**k == 0, "Thue-Morse divisor at same source")
            A=Q(max(c+1,0),p-q)
            require(Q(q**k) < (gs[0]+A)*Q(p,q)**(3*k), "height lower bound")
            require(q**4 > p**3, "this self-similar code is excluded asymptotically")
            rows.append(dict(m=m,k=k,source_bit_length=gs[0].bit_length(),
                             least_positive_source=str(gs[0]),
                             lower_bound_base=str(Q(q**4,p**3))))
        out.append(dict(name=name,p=p,q=q,offset=c,
                        prefix_repetition_lower_bound="j > (k log q - log(g0+A))/log(p/q)",
                        complexity_slope="log(q)/log(p/q)",thue_morse=rows))

    fixtures=[]
    for name,n,L,block,p,q,c,scale,shift,start in [
        ("three_step",106603,24,3,9,8,0,2,5,0),
        ("eleven_step",924287004271,44,11,2187,2048,0,128,17,0),
        ("ge_interior",61570880603,42,7,243,128,-9,36,5,7),
    ]:
        xs=orbit(n,L+1)
        gs=[]
        times=[]
        for t in range(start,L+1,block):
            if (xs[t]+shift)%scale:
                break
            times.append(t)
            gs.append((xs[t]+shift)//scale)
        bits=[]
        for i in range(len(gs)-1):
            e=q*gs[i+1]-p*gs[i]-c
            require(e in (0,1), "literal interior recurrence")
            bits.append(e)
        checks=repeated_word_checks(p,q,c,bits,gs)
        fixtures.append(dict(name=name,original_source=n,complete_mass_prefix=L,
                             map_times=times,map_states=gs,digits=bits,
                             repeated_word_checks=checks,
                             note="Last unmatched native block stays in the full mass test."))

    # Signed cycle is the exact exception to nonzero difference, not an
    # inconsistency in divisibility. Quinary analogue lacks the needed rate.
    signed=orbit(5,10,3,-1)
    require(signed[0] == signed[3] == signed[6] == 5, "signed repeated state is allowed")
    require(25**3 > 8**4, "native five analogous two-block rate does not exclude Thue-Morse")
    # For fair independent bits, equality of overlapping k-blocks also has
    # probability 2^-k: k equality constraints, a graph of disjoint paths.
    # Group j by ceil(j/128).  The exact union bound is below one.
    grouped_numerator = 16384*2 - 8128
    union_bound = Q(grouped_numerator,2**16)
    require(union_bound == Q(385,1024) < 1, "infinite nonrepetition-code union bound")
    # Explicit check of the overlapping-word rank count at small lengths.
    from itertools import product
    for k in range(1,6):
        for d in range(1,7):
            count = sum(bits[:k] == bits[d:d+k]
                        for bits in product((0,1),repeat=k+d))
            require(count == 2**d, "overlap equality probability is exactly 2^-k")
    return dict(restricted_cases=out,literal_fixtures=fixtures,
                signed_control="repeated state difference is zero",
                five_control="25^3>8^4; no analogous Thue-Morse exclusion from this rate",
                surviving_abstract_codes=dict(
                    forbidden_match_length="ceil(j/128)+16 for every earlier i<j",
                    union_bound=str(union_bound),positive_measure_lower_bound=str(1-union_bound),
                    caveat="These are abstract codes, not ordinary integer orbits."))


def collect():
    result=dict(compatible_banks=compatible_bank_tests(),
                fractional_transfer=contraction_tests(),
                source_height=height_tests())
    return result

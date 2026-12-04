"""Exact first tests for exception ranks and Hankel rationality.

Finite author evidence only; no native integer exclusion is asserted.
"""

from fractions import Fraction
from itertools import product
from math import isqrt


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def v2(n):
    require(n != 0, "v2(0) is not finite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def source(word, P=9, Q=8):
    modulus = Q ** len(word)
    inv = pow(P, -1, modulus)
    power = inv
    z = 0
    for e in word:
        z = (z - (P-Q)*e*power) % modulus
        power = power*Q*inv % modulus
    return z if z else modulus


def path(y, word, P=9, Q=8):
    out = [y]
    for e in word:
        p = P*y + (P-Q)*e
        require(p % Q == 0, "nonintegral native transition")
        y = p//Q
        out.append(y)
    return out


def T(n, c):
    return (3*n+c)//2 if n % 2 else n//2


def det(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    sign = 1
    previous = 1
    for k in range(n-1):
        if a[k][k] == 0:
            j = next((j for j in range(k+1, n) if a[j][k]), None)
            if j is None:
                return 0
            a[k], a[j] = a[j], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                value = a[i][j]*pivot-a[i][k]*a[k][j]
                require(value % previous == 0, "Bareiss division")
                a[i][j] = value//previous
            a[i][k] = 0
        previous = pivot
    return sign*a[-1][-1]


def hankel(values, k):
    return det([[values[i+j] for j in range(k)] for i in range(k)])


def exception_tests():
    count = 0
    increases = 0
    depth_examples = []
    for word in product((0,1), repeat=12):
        y0 = source(word)
        ys = path(y0, word)
        require(y0 >= 3, "positive Collatz dictionary")
        a = Fraction(0)
        b = Fraction(0)
        for s, e in enumerate(word):
            # Both controls follow the same one original; parity blocks swap.
            for c, n, target in ((1, 2*ys[s]-5, 2*ys[s+1]-5),
                                 (-1, 2*ys[s]+7, 2*ys[s+1]+7)):
                bits = []
                for _ in range(3):
                    bits.append(n % 2)
                    n = T(n, c)
                require(n == target and bits in ([1,1,0],[1,0,1]), "dictionary")
            da = Fraction(e*8**s, 9**(s+1))
            db = Fraction((1-e)*8**s, 9**(s+1))
            a += da
            b += db
            require(a+b == 1-Fraction(8,9)**(s+1), "discount sum")
            require(a == Fraction(8**(s+1)*ys[s+1]-9**(s+1)*y0,
                                  9**(s+1)), "carry")
            d0 = v2(ys[s]*(ys[s]+1))
            d1 = v2(ys[s+1]*(ys[s+1]+1))
            if d1 > d0:
                increases += 1
                if len(depth_examples) < 3:
                    depth_examples.append([y0, s, ys[s], ys[s+1], d0, d1])
        count += 1
    renewals = []
    for k in range(1,13):
        y = 8*(8**(2*k)-1)//9
        word = [0]+[1]*(2*k)
        ys = path(y, word)
        require(ys[1] == 8**(2*k)-1, "renewed center")
        require(v2(y*(y+1)) == 3, "initial depth")
        require(v2(ys[1]*(ys[1]+1)) == 6*k, "renewed depth")
        require(ys[-1] == 9**(2*k)-1, "end of one run")
        renewals.append([k, y, ys[1], ys[-1]])
    fixed_edges = []
    for y,e in ((7,1),(56,0)):
        z = path(y,[e])[-1]
        fixed_edges.append([y,z,y*(y+1),z*(z+1),v2(y*(y+1)),v2(z*(z+1))])
    for h in range(1,25):
        ys=path(8**(2*h)-1,[1]*(2*h))
        require(ys[h] == 72**h-1, "two-base dense midpoint")
        require(ys[h] % 8**h == 8**h-1, "all nonzero base-8 low digits")
        require(ys[h] % 9**h == 9**h-1, "all nonzero base-9 low digits")
    return {"words":count, "native_edges":12*count,
            "depth_increases":increases, "depth_examples":depth_examples,
            "rank_obstruction_edges":fixed_edges, "renewals":renewals,
            "two_base_dense_midpoint_parameters":24}


def determinant_tests():
    antidiagonal = []
    for k in (2,3,4,6,12,24,48):
        word = [0]*(k-1)+[1]+[0]*(k-1)
        y = source(word)
        ys = path(y, word)
        expected = (-1)**(k*(k-1)//2)
        require(hankel(word,k) == expected, "antidiagonal determinant")
        require(ys[-1]>y>0, "positive integer realization")
        antidiagonal.append({"k":k,"word":''.join(map(str,word)),
                             "source":str(y),"determinant":expected})
    paley = []
    for q in (7,31,263):
        residues = {j*j % q for j in range(1,q)}
        period = [int(j in residues) for j in range(q)]
        # For this finite input, verify the entire circulant Gram matrix
        # using its q distinct offsets, without a prime-distribution premise.
        correlation = [sum(period[j]*period[(j+r)%q] for j in range(q))
                       for r in range(q)]
        require(correlation[0] == (q-1)//2, "Gram diagonal")
        require(all(x == (q-3)//4 for x in correlation[1:]), "Gram off-diagonal")
        determinant_abs = ((q-1)//2)*((q+1)//4)**((q-1)//2)
        word = [period[j % q] for j in range(2*q-1)]
        y = source(word)
        path(y, word)
        if q <= 31:
            require(abs(hankel(word,q)) == determinant_abs, "Gram determinant")
        paley.append({"order":q,"period":''.join(map(str,period)),
                      "length":len(word),"source":str(y),
                      "determinant_abs":str(determinant_abs),
                      "above_8_power_order_minus_one":determinant_abs>8**(q-1)})
    return {"antidiagonal":antidiagonal,"paley":paley}


def periodic_tests():
    checked = 0
    integers = set()
    for h in range(1,13):
        for word in product((0,1),repeat=h):
            carry = sum(e*8**i*9**(h-1-i) for i,e in enumerate(word))
            z = Fraction(-carry,9**h-8**h)
            require(-1 <= z <= 0, "periodic interval")
            zz = z
            for e in word:
                zz = (9*zz+e)/8
            require(zz == z, "periodic orbit")
            if z.denominator == 1:
                integers.add(int(z))
            checked += 1
    require(integers == {-1,0}, "periodic integer exceptions")
    # Removing digit thinness must fail: every ordinary source continues at 3/2.
    y = 1
    values = [y]
    digits = []
    for _ in range(1024):
        e = y % 2
        require((3*y+e) % 2 == 0, "3/2 control")
        y = (3*y+e)//2
        values.append(y)
        digits.append(e)
    return {"periodic_words":checked,"integer_exceptions":sorted(integers),
            "3_over_2_control_prefix":''.join(map(str,digits[:64])),
            "3_over_2_checked_steps":len(digits),
            "3_over_2_hankels":[hankel(digits,k) for k in range(1,13)]}


def centered_hankel_tests():
    checked = 0
    nonzero = 0
    # A fixed positive source for each entire 12-step word. The determinant
    # identity uses the actual same-source states, never independent rows.
    for word in product((0,1), repeat=12):
        y = source(word)
        ys = path(y, word)
        for k in (2,3,4,5,6):
            udet = hankel([2*v+1 for v in ys], k)
            require(udet % 2**(k-1) == 0, "centered determinant denominator")
            twice_centered_det = udet//2**(k-1)
            # Square the derived Hadamard bound to keep the test exact.
            lhs = twice_centered_det**2 * 8**(2*(k-1))*16**(2*(k-1))
            rhs = 4*k**k*(y+1)**2*9**(2*(k-1))
            require(lhs <= rhs, "centered Hadamard bound")
            checked += 1
            nonzero += twice_centered_det != 0
    best = None
    for k in range(2,203):
        threshold_squared = Fraction(128**(2*(k-1)),
                                     4*k**k*9**(2*(k-1)))
        # Largest integer K=Y+1 strictly below the square root.
        K = isqrt(threshold_squared.numerator//threshold_squared.denominator)
        if K*K*threshold_squared.denominator >= threshold_squared.numerator:
            K -= 1
        if best is None or threshold_squared > best[0]:
            best = (threshold_squared,k,K-1)
    require(81*203 >= 256*64, "all orders >=203 have non-small bound")
    return {"checked":checked,"nonzero":nonzero,
            "best_order":best[1],"max_source_for_this_bound_at_shift0":best[2],
            "best_threshold_squared":[str(best[0].numerator),str(best[0].denominator)],
            "bound_useless_at_all_orders_at_least":203}


def localized_kernel_tests():
    # Fejer order H=4^L, modulus M=8^L. For nonzero circular distance d,
    # normalized Fejer kernel <= min(1,(M/(2H*d))^2).
    # Ceiling every term on a 64-bit dyadic grid certifies an upper bound.
    precision = 2**64
    rows=[]
    for L in range(4,13):
        M=8**L
        H=4**L
        D=M//(2*H)
        zs=sorted(source(w) % M for w in product((0,1),repeat=L))
        require(len(set(zs)) == 2**L, "unique native cylinders")
        require(zs[0] == 0 and zs[-1] == M-1, "exceptional atoms")
        nonexception=zs[1:-1]
        maximum_cdf_numerator=max(max(abs(i*M-len(zs)*z),
                                      abs((i+1)*M-len(zs)*z))
                                  for i,z in enumerate(zs))
        values=[]
        for Y in (1,3,7,56,63,53304,198535,zs[1]):
            if Y+1 >= M:
                continue
            total=0
            for z in nonexception:
                d=min(abs(z-Y),M-abs(z-Y))
                if d == 0:
                    total+=precision
                else:
                    total+=min(precision,(precision*D*D+d*d-1)//(d*d))
            actual_survivor=Y in nonexception
            require(not actual_survivor or total>=precision, "kernel misses survivor")
            values.append({"Y":Y,"upper_numerator":str(total),
                           "upper_denominator":str(precision),
                           "certifies_exit":total<precision,
                           "actual_survivor":actual_survivor})
        rows.append({"L":L,"M":M,"H":H,"min_positive_residue":zs[1],
                     "raw_star_discrepancy_numerator":maximum_cdf_numerator,
                     "raw_star_discrepancy_denominator":M,
                     "source_tests":values})
    L=8
    all_residues={source(w,3,2) % 2**L for w in product((0,1),repeat=L)}
    require(all_residues == set(range(2**L)), "3/2 full-language control")
    require(1 in all_residues-{0,2**L-1}, "positive 3/2 kernel atom retained")
    return rows


def lifting_test():
    # Residue-tree refinement, NOT a new orbit original at each step.
    count=0
    for L in range(1,9):
        for w in product((0,1),repeat=L):
            M=8**L
            z=source(w)%M
            v=path(z,w)[-1]
            for e in (0,1):
                k=(-v-e)%8
                child=z+k*M
                require(child == source(w+(e,))%(8*M), "native lift")
                vp=(9*v+9**(L+1)*k+e)//8
                require(path(child,w+(e,))[-1] == vp, "native lift endpoint")
                count+=1
    return count


def native_cycles():
    out = []
    for a,b,m in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        y=m
        A=0
        C=0
        t=0
        seen=set()
        while y not in seen:
            seen.add(y)
            value = a*y+b
            alpha = v2(value)
            C = a*C+2**A
            A += alpha
            y=value//2**alpha
            t+=1
        require(y == m, "named cycle")
        D=2**A-b*C-a**t
        require((a**t>2**A) == (b<0), "signed lap multiplier")
        lap_A,lap_t=A,t
        y=m
        cumulative_A=0
        cumulative_C=0
        for r in range(1,33):
            for _ in range(lap_t):
                value=a*y+b
                alpha=v2(value)
                cumulative_C=a*cumulative_C+2**cumulative_A
                cumulative_A+=alpha
                y=value//2**alpha
            require(y == m and cumulative_A == r*lap_A, "repeat the same cycle")
            Dr=2**cumulative_A-b*cumulative_C-a**(r*lap_t)
            require(Dr == (a**(r*lap_t)-2**(r*lap_A))*(m-1), "repeated offset")
        out.append({"a":a,"b":b,"start":m,"steps":t,"A":A,"D":D,
                    "lap_P":a**t,"lap_Q":2**A,"checked_laps":32})
    require([row["D"] for row in out] == [4,2224,-36,-48], "cycle offsets")
    return out

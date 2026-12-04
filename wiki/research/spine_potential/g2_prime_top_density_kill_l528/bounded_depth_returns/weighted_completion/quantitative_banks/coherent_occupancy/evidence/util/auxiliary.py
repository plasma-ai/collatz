"""Exact first tests of the HP audit and the two-prime invariance proposal.

All inputs and checks are explicit. Formal and rational controls are marked;
none is represented as a hypothetical divergent original integer orbit.
"""
from fractions import Fraction as F
from flint import fmpz_mat


from .checks import need


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def crt(rows):
    x, modulus = 0, 1
    for a, q in rows:
        x += modulus * ((a-x) * pow(modulus, -1, q) % q)
        modulus *= q
    return x, modulus


def two_prime(p=243, q=128):
    D = p-q
    points = [F(q, p+q), F(p, p+q)]
    for j, x in enumerate(points):
        need(residue(x, q) == j, 'future binary residue')
        need(F(p, q)*x-F(D, q)*j == points[1-j], 'rational two-cycle')
        need(residue(points[1-j], p) == j, 'past binary residue')
    need(residue(p*points[1], q) not in (0, 1), 'multiplication p fails future set')
    need(residue(q*points[0], p) not in (0, 1), 'multiplication q fails past set')
    lifts = []
    for m in (1, 2, 3, 4, 8):
        x, modulus = crt([(residue(points[0], q**m), q**m),
                          (residue(points[0], p**m), p**m), (107, D)])
        need(0 < x < modulus and x % D == 107, 'canonical positive original center')
        y = x
        future = []
        for j in range(m):
            s = y % q
            need(s == j % 2, 'finite future matches periodic control')
            future.append(s)
            y = (p*y-D*s)//q
            need(y > 0 and y % D == 107, 'positive forward endpoint')
        y = x
        past = []
        for j in range(m):
            s = y % p
            need(s == (j+1) % 2, 'finite past matches periodic control')
            past.append(s)
            y = (q*y+D*s)//p
            need(y > 0 and y % D == 107, 'positive backward endpoint')
        lifts.append(dict(depth=m, center=str(x), modulus=str(modulus),
                          original_source=str(y), past=past, future=future))
    return dict(points=list(map(str, points)),
                p_times_second_mod_q=residue(p*points[1], q),
                q_times_first_mod_p=residue(q*points[0], p),
                rational_point_mod_D=residue(points[0], D),
                original_class_coordinate=107, refreshed_positive_lifts=lifts)


def hp_audit():
    p, q, J, d, M = 243, 128, 2, 14, 42
    N, E = J*(d+1), M-d-1
    need((N, E, N-E) == (30, 27, 3), 'near-square dimensions')
    ratios = []
    for d in (14, 140, 1400):
        N, E = J*(d+1), J*d-1
        ratios.append(dict(d=d, M=3*d, N=N, E=E, nullity_lower=N-E,
                           siegel_exponent=str(F(E, N-E))))
    # Evaluation at r is not sufficient data for coefficientwise squaring.
    r = F(q, p)
    h = [-q, p]
    evaluated = sum(c*r**i for i, c in enumerate(h))
    defect_evaluated = sum((c*c-c)*r**i for i, c in enumerate(h))
    need(evaluated == 0, 'formal zero evaluation')
    need(defect_evaluated == q*(p+q) != 0, 'Hadamard defect escapes evaluation')
    # The Hadamard defect is exactly zero on binary coefficient windows.
    binary = [0, 1, 1, 0, 1, 0, 0, 1]
    need(all(c*c-c == 0 for c in binary), 'binary Hadamard identity')
    need(4*4-4 == 12, 'full-digit seed-four control')
    # Compute the exact rational kernel dimension independently of LLL.
    p, q, y0, d, M, J = 243, 128, 1000, 14, 42, 2
    y, digits = y0, []
    for _ in range(M):
        a, s = divmod(y, q)
        digits.append(s)
        y = p*a+s
    S = [digits[0]]+[b-a for a,b in zip(digits, digits[1:])]
    powers = [[1]+[0]*(M-1), S]
    powers.append([sum(S[i]*S[k-i] for i in range(k+1)) for k in range(M)])
    matrix = [[powers[j][k-i] for j in range(1,J+1) for i in range(d+1)]
              for k in range(d+1,M)]
    phi = []
    for j in range(1,J+1):
        for i in range(d+1):
            # p^d times the exact rational evaluation, including B_A.
            value = p**(d-i)*q**i*y0**j
            value -= sum(powers[j][k-i]*q**k*p**(d-k) for k in range(i,d+1))
            phi.append(value)
    rank = fmpz_mat(matrix).rank()
    augmented_rank = fmpz_mat(matrix+[phi]).rank()
    need(rank == 27 and augmented_rank == 28, 'complete HP rank and nonzero image')
    return dict(siegel_near_square=ratios,
                formal_Hadamard_counterexample=dict(coefficients=h,
                    evaluation=str(evaluated), defect_evaluation=str(defect_evaluated)),
                exact_full_digit_HP=dict(N=30, constraint_rank=rank, kernel_dimension=30-rank,
                   rank_with_phi=augmented_rank, zero_evaluation_kernel_dimension=30-augmented_rank,
                   nonzero_evaluation_image=True),
                no_affordable_nonvanishing_vector_asserted=True)


def integral_pole_controls():
    output = []
    for p, q, y0 in ((243,128,1000), (3,2,27), (3125,128,1000), (243,128,4)):
        y, digits, quotients = y0, [], []
        for _ in range(80):
            a, s = divmod(y, q)
            quotients.append(a)
            digits.append(s)
            y = p*a+s
        coefficients = [digits[0]]+[b-a for a,b in zip(digits, digits[1:])]
        need(coefficients[0]-y0 == -q*quotients[0], 'constant pole identity')
        for k in range(1, len(digits)):
            need(coefficients[k] == p*quotients[k-1]-q*quotients[k], 'pole identity')
        output.append(dict(p=p,q=q,seed=y0,terms=len(digits),
                           binary=all(s in (0,1) for s in digits),
                           nonzero_Hadamard_coefficients=sum(s*s-s != 0 for s in digits)))
    for seed, expected in ((5,3),(17,11)):
        x, steps = seed, 0
        while True:
            x = (3*x-1)//2 if x % 2 else x//2
            steps += 1
            if x == seed:
                break
            need(steps < 100, 'signed control closes')
        need(steps == expected, 'signed cycle length')
    return output


def run():
    result = dict(HP=hp_audit(), two_prime=two_prime(),
                  integral_identity_controls=integral_pole_controls())
    return result

"""Source-by-source causal restitution of record-free donor refunds."""
from fractions import Fraction as F
from .clipped_records import forest, require, first_hit
from .free_donor_probe import donors



def marked_free(z, Y):
    stack = [(2*z, 0, 1, 0, 2*z)]
    seen, terms = {z}, {}
    while stack:
        y, o, m, b, peak = stack.pop()
        if y > Y or y in seen:
            continue
        seen.add(y)
        require((1 << m)*z == 3**o*y+b, 'complete first-hit affine donor')
        if y >= peak:
            terms[y] = F(3**(2*o), 1 << (2*m))
        stack.append((2*y, o, m+1, 2*b, max(peak, 2*y)))
        if y % 3 == 2:
            p = (2*y-1)//3
            stack.append((p, o+1, m+1, 3**o+2*b, max(peak, p)))
    k = 0
    while (1 << k)*z <= Y:
        k += 1
    return terms, k


def certificate():
    N, mult = 8192, 64
    edges = forest(N)
    A = [F(0) for _ in range(N+1)]
    W = [F(1) for _ in range(N+1)]
    R = [F(0) for _ in range(N+1)]
    lambdas = [F(1) for _ in range(N+1)]
    for z in range(1, N+1):
        if z % 3 == 2:
            R[z] = F(donors(z, mult*z)['lower'])
            g6 = F(2*z-1, 2*z)**6
            W[z] = 1+max(F(0), g6*A[z]-R[z])
            lambdas[z] = max(F(0), g6-R[z]/A[z])
        if edges[z] and edges[z][0] <= N:
            v, o, m, b = edges[z]
            A[v] += F(3**(2*o), 1 << (2*m))*W[z]
    record, P, E = [27], [F(1)], [F(0)]
    while edges[record[-1]] and edges[record[-1]][0] <= N:
        n = record[-1]
        z, o, m, b = edges[n]
        k2 = F(3**(2*o), 1 << (2*m))
        g6 = F(2*z-1, 2*z)**6
        record.append(z)
        P.append(P[-1]*g6*k2)
        E.append(A[z]-k2*W[n])
    final = record[-1]
    index = {z:j for j,z in enumerate(record)}
    used = set()
    allocations = [F(0) for _ in record]
    paid = outstanding = repaid = F(0)
    matched = unreturned = 0
    tail_terms = []
    for j,z in enumerate(record[1:], 1):
        terms, k = marked_free(z, mult*z)
        require(1+sum(terms.values(),F(0))+F(4,3)*F(1,4**k) == R[z],
                'complete finite supplier with exact dyadic tail')
        while (1 << k)*z < final:
            terms[(1 << k)*z] = F(1,4**k)
            k += 1
        tail = F(4,3)*F(1,4**k)
        paid += tail/P[j]
        outstanding += P[-1]*tail/P[j]/(final*final)
        tail_terms.append({'record': z, 'first_tail_source_at_least_final': (1 << k)*z})
        for y,h2 in terms.items():
            require(y not in used, 'one original free source donates only once on this spine')
            used.add(y)
            paid += h2/P[j]
            if y < final:
                zpay, o, m, b = edges[y]
                ell = index[zpay]
                require(ell > j and y != record[ell-1], 'future side-parent repayment')
                require(record[ell-1] < y < zpay, 'original source crosses its own boundary once')
                raw = F(3**(2*o), 1 << (2*m))
                credit = F(2*zpay-1, 2*zpay)**6*raw/P[ell]
                require(credit >= h2/P[j], 'repayment dominates the earlier donor charge')
                allocations[ell] += raw
                repaid += credit
                matched += 1
            else:
                value = P[-1]*h2/P[j]/(final*final)
                require(value <= F(1, y*y), 'unreturned source retains original weight bound')
                outstanding += value
                unreturned += 1
    for j in range(1,len(record)):
        require(allocations[j] <= E[j], 'every repayment is inside actual other-parent mass')
    require(paid == sum(((R[z]-1)/P[j] for j,z in enumerate(record[1:],1)),F(0)),
            'all refund charges accounted for without repeated donors')
    require(outstanding <= F(1,final-1), 'remaining liabilities lie in the original source tail')
    initial = P[-1]*W[27]/(final*final)
    lower = initial-outstanding
    actual = W[final]/(final*final)
    require(actual >= lower, 'causal lower bound for the full interval recurrence')
    # A donor with a previous record: not in the free supplier. Its two-ended
    # state is a concrete first test for a future coupled-interval extension.
    fixture = first_hit(1053, 395, lambdas)
    require(fixture['physical_maximum'] == 1580 and fixture['records'] == 1,
            'actual nonfree donor has a larger past record')
    require(F(fixture['h']) == F(3,8), 'nonfree sibling donor exact clock')
    require(edges[1580][0] == 1619, 'later side-parent return of the nonfree donor')
    out = {'record_spine': record, 'matched_original_sources': matched,
           'finite_unreturned_sources': unreturned, 'exact_dyadic_tails': tail_terms,
           'normalized_initial': str(initial), 'outstanding': str(outstanding),
           'lower': str(lower), 'actual': str(actual),
           'initial_decimal': float(initial), 'outstanding_decimal': float(outstanding),
           'lower_decimal': float(lower), 'actual_decimal': float(actual),
           'donor_total_decimal': float(paid), 'repayment_total_decimal': float(repaid),
           'nonfree_donor_fixture': fixture}
    return out

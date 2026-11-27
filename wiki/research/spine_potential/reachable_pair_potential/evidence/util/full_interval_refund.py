"""Exact full-interval free-donor supplier, retaining mixed words and maxima."""
from fractions import Fraction as F
from .clipped_records import forest, require, first_hit
from .free_donor_probe import donors



def run(N, multiple):
    edges = forest(N)
    A = [F(0) for _ in range(N+1)]
    W = [F(1) for _ in range(N+1)]
    lambdas = [F(1) for _ in range(N+1)]
    R = [F(0) for _ in range(N+1)]
    parents = [[] for _ in range(N+1)]
    deep_rich, resets, rows, visits = [], [], [], 0
    for z in range(1, N+1):
        if z % 3 == 2:
            Y = multiple*z if multiple else max(128*z, z**3)
            census = donors(z, Y)
            R[z] = F(census['lower'])
            visits += census['visited_states']
            g6 = F(2*z-1, 2*z)**6
            W[z] = 1+max(F(0), g6*A[z]-R[z])
            lambdas[z] = max(F(0), g6-R[z]/A[z])
            require(A[z]-(W[z]-1) <= R[z]+(1-g6)*A[z], 'complete interval payment')
            if R[z] > F(9, 4) and z % 9 == 8:
                deep_rich.append({'z': z, 'supplier': str(R[z]),
                                  'supplier_decimal': float(R[z]), 'W': str(W[z]),
                                  'parents': parents[z]})
            if not lambdas[z]:
                resets.append(z)
        if edges[z] and edges[z][0] <= N:
            v, o, m, b = edges[z]
            A[v] += F(3**(2*o), 1 << (2*m))*W[z]
            parents[v].append(z)
    lo = 1
    while 2*lo-1 <= N:
        z = max(range(lo, 2*lo), key=lambda x: W[x]/(x*x))
        rows.append({'lo': lo, 'hi': 2*lo-1, 'max_at': z,
                     'value': str(W[z]/(z*z)), 'decimal': float(W[z]/(z*z))})
        lo *= 2
    # Fixed-source reflected budget including every other first-record parent.
    n, P, sides, payments = 27, F(1), F(0), F(0)
    spine = []
    while n <= N and edges[n] and edges[n][0] <= N:
        z, o, m, b = edges[n]
        k2, g6 = F(3**(2*o), 1 << (2*m)), F(2*z-1, 2*z)**6
        E = A[z]-k2*W[n]
        PP = P*g6*k2
        require(W[z]/PP == max(1/PP, W[n]/P+(g6*E+1-R[z])/PP),
                'full source reflected budget with interval supplier')
        sides += g6*E/PP
        payments += (R[z]-1)/PP
        spine.append({'record': z, 'supplier': str(R[z]), 'R_decimal': float(R[z]),
                      'W_over_P': str(W[z]/PP), 'side_total': str(sides),
                      'donor_total': str(payments),
                      'side_decimal': float(sides), 'donor_decimal': float(payments)})
        n, P = z, PP
    marked = [first_hit(y, z, lambdas) for y, z in
              ((19, 11), (56, 11), (171, 395), (27, 4616), (82, 4616)) if z <= N]
    return {'N': N, 'multiple': multiple, 'inverse_states_visited': visits,
            'deep_rich': deep_rich, 'resets': resets, 'shells': rows,
            'spine_27': spine, 'marked_fixtures': marked}

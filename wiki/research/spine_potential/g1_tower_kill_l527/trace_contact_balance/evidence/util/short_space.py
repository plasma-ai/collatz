"""First tests of the two-window grade lemma's cheap rank-two short space."""
from common import *
from math import ceil

def run(k):
    T, r, c, b, h = params(k)
    rank = 4 * k + 42
    C = k + 19
    j = rank - C
    data = load_basis(k)
    rows = sorted(data['P'], key=lambda v: sum((x * x for x in v)))[:j]
    eps = M.signs(r)
    G = fmpq_poly(list(eps))
    pairs = [(fmpq_poly(v[:h + 1]), fmpq_poly(v[h + 1:])) for v in rows]
    require(fmpz_mat(rows).rank() == j, 'short_space: fmpz_mat(rows).rank() == j')
    require(j > h - (c - k) + 1, 'short_space: j > h - (c - k) + 1')
    height = (1 + (T - h) * log2(2 ** (k - 1) + 1) + rank / 2 * log2(1 + (h + 1) ** 2) + rank / 2 * log2(rank)) / (C + 1)
    for P in pairs:
        M.contact(P, G, T, h)
    maxlog = max((0.5 * log2(sum((x * x for x in v))) for v in rows))
    require(maxlog < height, 'short_space: maxlog < height')
    X = fmpq_poly([0, 1])
    common = None
    certificates = []
    for a in range(j):
        for bb in range(a + 1, j):
            cross = M.determinant(pairs[a], pairs[bb])
            quot, rem = divmod(cross, X ** T)
            require(not rem, 'short_space: not rem')
            if quot:
                common = quot if common is None else common.gcd(quot)
                certificates.append([a, bb])
                if common.degree() == 0:
                    break
        if common is not None and common.degree() == 0:
            break
    require(common is not None and common.degree() <= C, 'short_space: common is not None and common.degree() <= C')
    guards = []
    for aa, eta in ((3, 1), (3, -1), (5, 1)):
        w = fmpq(2 ** (2 * k + 25), aa ** (2 * k + 18))
        require(M.determinant(pairs[0], pairs[1])(w), 'short_space: M.determinant(pairs[0], pairs[1])(w)')
        guards.append({'a': aa, 'eta': eta, 'pair': [0, 1], 'margins': [M.stage_form(pairs[t], k, M.grade(pairs[t]), True, aa, eta)[0] for t in (0, 1)]})
    ans = {'k': k, 'T': T, 'rank': rank, 'selected_dimension': j, 'residual_degree_budget': C, 'max_rank_one_dimension': h - (c - k) + 1, 'proved_height_upper_log2': height, 'finite_max_pair_norm_log2': maxlog, 'cross_gcd_degree': common.degree(), 'gcd_cross_indices': certificates, 'native_guards': guards}
    (OUTPUT / f'press_shortspace_{k}.json').write_text(json.dumps(ans))
    print(json.dumps({key: val for key, val in ans.items() if key != 'gcd_cross_indices'}), flush=True)

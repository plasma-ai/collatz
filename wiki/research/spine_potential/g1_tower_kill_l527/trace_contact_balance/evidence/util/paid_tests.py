"""Finite proper-subfield, evaluated-content and paid-quotient obligations."""
from common import require, load_basis, params, M, fmpq_poly
from flint import nmod_poly
import anchor_bad_multiplier
import anchor_criterion
import anchor_triple_score
import confluent_content
import evaluation_image
import fiber_injectivity
import gapD_exact
import isotropic_omega
import repair_limits
import root_line_repair
import stage_rel_exact
import subfield_parity


def three_residuals(k):
    T, r, c, b, h = params(k)
    rows = sorted(load_basis(k)['P'], key=lambda v: sum(x*x for x in v))[:3]
    G = fmpq_poly(list(M.signs(r)))
    X = fmpq_poly([0, 1])
    pairs = [(fmpq_poly(v[:h+1]), fmpq_poly(v[h+1:])) for v in rows]
    for pair in pairs:
        M.contact(pair, G, T, h)
    crosses = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        cross, rem = divmod(M.determinant(pairs[i], pairs[j]), X**T)
        require(not rem and all(v.denominator == 1 for v in cross.coeffs()),
                f'k={k}: integral residual on the first three complete pairs')
        require(cross.degree() == {4: 56, 5: 60}[k],
                f'k={k}: full residual degree')
        crosses.append(cross)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        require(crosses[i].gcd(crosses[j]).degree() == 0,
                f'k={k}: two residuals are coprime over Q')
        reduced = [nmod_poly([int(x) % 11 for x in crosses[z].coeffs()], 11)
                   for z in (i, j)]
        require(all(v.degree() == crosses[z].degree() for v, z in zip(reduced, (i, j)))
                and reduced[0].gcd(reduced[1]).degree() == 0,
                f'k={k}: degree-preserving coprimality certificate modulo eleven')


def run(quick=False):
    domain = (3, 4) if quick else (3, 4, 5)
    exact_cf = {3: {3: 2915, 5: 1996}, 4: {3: 152036, 5: 33505},
                5: {3: 87019, 5: 148239}}
    gauss_loss = {3: {3: 991, 5: 1451}, 4: {3: 1155, 5: 1692},
                  5: {3: 1333, 5: 1952}}
    for k in domain:
        for a in (3, 5):
            anchor = anchor_criterion.run(k, a)
            require(anchor['good_rows'] == ({3: 4, 5: 3}[a] if k == 3 else 4*k+42),
                    f'k={k}, a={a}: exact contraction count on all retained rows')
            anchor_triple_score.run(k, a)
            im = evaluation_image.run(k, a)
            require(im['image_index'] == '2', f'k={k}, a={a}: full evaluated image index two')
            om = isotropic_omega.run(k, a)
            require(om['certified_deficit_bits'] == gauss_loss[k][a],
                    f'k={k}, a={a}: outward shortest-vector loss')
            cf = repair_limits.run(k, a)
            require(cf['max_cf_partial_quotient'] == exact_cf[k][a],
                    f'k={k}, a={a}: exact maximum Euclidean quotient')
    repair_limits.small_cf_check()
    repair_limits.central_flip_control()
    for k in ((4,) if quick else (4, 5)):
        three_residuals(k)
        sub = subfield_parity.run(k)
        require(sub['congruence_ranks'] == {4: [16, 58, 58], 5: [32, 62, 62, 62]}[k],
                f'k={k}: full coupled-cut congruence ranks')
        require(sub['full_image_content'] == 2**(k-2) and sub['binary_image_rank'] == 0
                and sub['divided_binary_rank'] == 2,
                f'k={k}: raw class collapse and paid content repair')
        for a in (3, 5):
            root_line_repair.run(k, a)
            anchor_bad_multiplier.run(k, a)
        for t in (1, 3, 20):
            seeds = confluent_content.grade_seeds(k, t)
            for a in (3, 5):
                out = confluent_content.run(k, t, a, seeds)
                require(out['margins']['1'] == out['margins']['-1'],
                        f'k={k}, a={a}, t={t}: both original-prefix signs')
                require(all(m > 0 if a == 3 else m < 0 for m in out['margins']['1']),
                        f'k={k}, a={a}, t={t}: native margin control')
    for k in (4, 5, 6, 7):
        out = fiber_injectivity.run(k)
        require(out['fiber_map_rank'] == {4: 16, 5: 32, 6: 64, 7: 70}[k],
                f'k={k}: compressed binary fiber rank')
    for k in (3, 4):
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            stage_rel_exact.run(k, a, eta)
    gapD_exact.small_check()
    deltas = {3: {3: -1455, 5: -955}, 4: {3: 295, 5: 5530},
              5: {3: 9477, 5: 35657}, 6: {3: 52042, 5: 168579}}
    for k in ((3, 4) if quick else (3, 4, 5, 6)):
        for a in (3, 5):
            out = gapD_exact.run(k, a)
            require(out['certified_delta_integer'] == deltas[k][a],
                    f'k={k}, a={a}: outward enlarged-box certificate')

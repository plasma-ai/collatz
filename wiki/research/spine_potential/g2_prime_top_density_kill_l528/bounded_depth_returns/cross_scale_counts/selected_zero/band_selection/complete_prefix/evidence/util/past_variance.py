"""Canonical past martingale budget and its exact future overlap.

The budget is an identity on a finite tree of literal integers. It does not
assert a uniform arithmetic estimate for the overlapping future coefficients.
"""

from collections import defaultdict
from fractions import Fraction as Q
import json

from locations import OUTPUT as HERE


def need(p, message):
    if not p:
        raise RuntimeError(message)


data = json.loads((HERE / 'aggregate_60.json').read_text())
nodes = defaultdict(lambda: [0, 0])
meta = {(): (0, 0, 0)}
leaves = set()
for p in data['P']:
    if p % 16 == 4:
        continue
    r = 0 if p % 16 == 8 else 1
    z = p
    j = k = c = 0
    w = ()
    nodes[w][r] += 1
    while k < 39:
        d = 3 if (2 * z - 1) % 27 == 0 else 2
        need((2 * z - 1) % 3**d == 0, 'past divisibility')
        z = 2**d * ((2 * z - 1) // 3**d)
        c = 2 ** (d + 1) * c + 2**d * 3**k
        j += d + 1
        k += d
        w += (d,)
        need(z >= 4, 'positive oldest endpoint')
        nodes[w][r] += 1
        need(w not in meta or meta[w] == (j, k, c), 'unique prefix state')
        meta[w] = (j, k, c)
    need(w not in leaves, 'one literal integer per full canonical word')
    leaves.add(w)

total = sum(nodes[()])
root_budget = Q(nodes[()][0] * nodes[()][1], total)
energies = {}
by_cost = defaultdict(lambda: Q(0))
for w, rs in list(nodes.items()):
    if w in leaves:
        need(sum(rs) == 1, 'pure terminal current bit')
        continue
    left = nodes.get(w + (2,), [0, 0])
    right = nodes.get(w + (3,), [0, 0])
    need([left[i] + right[i] for i in (0, 1)] == rs, 'canonical disjoint children')
    t = sum(rs)
    t2 = sum(left)
    t3 = sum(right)
    det = left[0] * right[1] - right[0] * left[1]
    v = Q(det * det, t * t2 * t3) if t2 * t3 else Q(0)
    energies[w] = v
    by_cost[meta[w][1]] += v
need(sum(energies.values()) == root_budget, 'whole tree martingale variance identity')

profiles = []
live_budget = Q(0)
overlap_budget = Q(0)
first_cone_failure = None
for ell in range(36):
    hm = 16 * 3**ell
    hc = 16 * 3 ** (ell + 3)
    parent = defaultdict(int)
    child = defaultdict(int)
    for a in data['F']:
        parent[a % hm] += 1
        child[a % hc] += 1
    vv = Q(0)
    qq = Q(0)
    correction = Q(0)
    live = Q(0)
    overlap = Q(0)
    nonzero = 0
    for w, rs in nodes.items():
        j, k, c = meta[w]
        if k >= ell and (not w or k - w[-1] < ell):
            mod = 3**ell
            rho = (c * pow(2**j, -1, mod)) % mod if mod > 1 else 0
            coeff = {
                r: parent[(rho + mod * (((r - rho) * pow(mod, -1, 16)) % 16)) % hm]
                for r in (8, 12)
            }
            edges = rs[0] * coeff[8] + rs[1] * coeff[12]
            if first_cone_failure is None and sum(rs) > 0 and 2 * max(rs) > 3 * min(rs):
                left = nodes.get(w + (2,), [0, 0])
                right = nodes.get(w + (3,), [0, 0])
                first_cone_failure = dict(
                    ell=ell,
                    prefix=w,
                    rows=rs,
                    weights=[[left[i], right[i]] for i in (0, 1)],
                    selected_parent_edges=edges,
                )
        if k != ell or w not in energies:
            continue
        left = nodes.get(w + (2,), [0, 0])
        right = nodes.get(w + (3,), [0, 0])
        t = sum(rs)
        t2 = sum(left)
        t3 = sum(right)
        if not t2 * t3:
            continue
        det = left[0] * right[1] - right[0] * left[1]
        arrays = {}
        pm = 3 ** (ell + 3)
        for d, phase in ((2, 23), (3, 14)):
            rho = ((c + phase * 3**k) * pow(2**j, -1, pm)) % pm
            for r in (8, 12):
                literal_phase = rho + pm * (((r - rho) * pow(pm, -1, 16)) % 16)
                arrays[r, d] = child[literal_phase]
        mixed = arrays[8, 2] - arrays[8, 3] - arrays[12, 2] + arrays[12, 3]
        v = energies[w]
        factor = Q(t2 * t3, t)
        vv += v
        qq += factor * mixed * mixed
        correction += Q(det, t) * mixed
        if any(arrays.values()):
            live += v
        if mixed:
            overlap += v
            nonzero += 1
    need(
        correction * correction <= vv * qq, 'Cauchy bound with one past variance budget'
    )
    live_budget += live
    overlap_budget += overlap
    profiles.append(
        dict(
            ell=ell,
            variance=vv,
            future_square=qq,
            correction=correction,
            cauchy_square=vv * qq,
            live_variance=live,
            overlap_variance=overlap,
            nonzero_mixed_coefficients=nonzero,
        )
    )
expected = json.loads((HERE / 'marginal_correction_result.json').read_text())
for row in profiles[:12]:
    need(
        row['correction']
        == Q(expected['profiles'][row['ell']]['bands'][0]['correction']),
        'independent tree correction matches complete four-state output',
    )


def encode(x):
    if isinstance(x, Q):
        return str(x)
    raise TypeError(type(x).__name__)


out = dict(
    b=60,
    relevant_integers=total,
    canonical_leaves=len(leaves),
    internal_nodes=len(energies),
    root_counts=nodes[()],
    root_variance=root_budget,
    sum_tree_variance=sum(energies.values()),
    live_child_variance=live_budget,
    mixed_future_overlap_variance=overlap_budget,
    first_unconditional_cone_failure=first_cone_failure,
    variance_by_cost=by_cost,
    profiles=profiles,
    standing='Exact finite checks of a uniform identity. The required arithmetic overlap bound is open.',
)
(HERE / 'past_variance_result.json').write_text(
    json.dumps(out, indent=2, default=encode) + '\n'
)
print(
    json.dumps(
        {
            k: out[k]
            for k in (
                'b',
                'relevant_integers',
                'canonical_leaves',
                'internal_nodes',
                'root_counts',
                'root_variance',
                'live_child_variance',
                'mixed_future_overlap_variance',
                'first_unconditional_cone_failure',
            )
        },
        indent=2,
        default=encode,
    )
)

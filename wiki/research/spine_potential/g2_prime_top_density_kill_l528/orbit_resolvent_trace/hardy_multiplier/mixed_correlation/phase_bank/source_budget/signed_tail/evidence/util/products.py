"""First exact tests of products of retained, phase-resolved source columns."""

from tail_paths import require
from collections import Counter
import importlib.util
import scale_dissipation as p
from flint import fmpq, fmpq_mat, ctx

ctx.threads = 1


def product_centered(f, g):
    out = Counter()
    for (h, d), a in f.items():
        for (k, e), b in g.items():
            out[h + k, d + e] += a * b
    mean = out.pop((0, 0), 0)
    return ({k: v for k, v in out.items() if v}, mean)


def run_case(label, n, a, c, N, r, xs=None, starts=None, actual=True):
    if xs is None:
        xs, starts = p.complete_case(n, N + 1, a, c)
    native = [[{(0, 0): 1}] for _ in range(r + 1)]
    for cut in sorted({4, min(16, N), N}):
        if cut > N:
            continue
        closed = [{(0, 0): 1}]
        for scale in range(r + 1):
            features, _, _ = p.current_features(xs[:cut], starts, scale)
            native[scale] = p.independent_extension(native[scale], features)
            closed = p.independent_extension(closed, native[scale][1:])
    require(len(closed) <= 32, 'len(closed) <= 32')
    products = []
    for i in range(1, len(closed)):
        for j in range(i, len(closed)):
            f, mean = product_centered(closed[i], closed[j])
            if f:
                products.append(f)
    extended = p.independent_extension(closed, products)
    coords = {v for f in extended for v in f}
    width = max((h for h, d in coords)) - min((h for h, d in coords))
    ys = [p.step(x, a, c) for x in xs[:N]]
    forcing = [t for t in range(N) if ys[t] != xs[t + 1]]
    if actual:
        require(not forcing, 'not forcing')
    ac = p.parity_counts(xs[:N], ys, width)
    lam = fmpq(1, 4**r)
    G = p.matrix(extended, ac, lam)
    m = len(closed)
    oldG = fmpq_mat([[G[i, j] for j in range(m)] for i in range(m)])
    oldq, oldw = p.solve(oldG)
    newq, neww = p.solve(G)
    require(neww <= oldw, 'neww <= oldw')
    gain = oldw - neww
    embedded = p.padded(oldq, len(extended))
    require(gain == p.sq(G, embedded - newq), 'gain == p.sq(G, embedded - newq)')
    origG = p.matrix(extended, p.autocorrelation(xs[:N], width), lam)
    _, origw = p.solve(origG)
    if actual:
        require(
            abs(origw - neww) <= min(fmpq(1), 2 * fmpq(1, 2**r) + 4 * lam),
            'abs(origw - neww) <= min(fmpq(1), 2 * fmpq(1, 2 ** r) + 4 * lam)',
        )
    oldcoords = {v for f in closed for v in f}
    row = dict(
        label=label,
        n=n,
        a=a,
        c=c,
        N=N,
        r=r,
        old_dimension=m,
        product_dimension=len(extended),
        old_w=str(oldw),
        product_w=str(neww),
        full_joint_gain=str(gain),
        original_product_cost=str(origw),
        product_new_frequencies=len(coords - oldcoords),
        forcing_failures=forcing,
        fixed_source=actual,
    )
    return row


def run():
    out = []
    for label, n, a, c, N, r in [
        ('cycle', 1, 3, 1, 16, 2),
        ('source27', 27, 3, 1, 64, 4),
        ('source27_late', 27, 3, 1, 80, 3),
        ('power', 2**16, 3, 1, 32, 2),
        ('odd_completion', (4**8 - 1) // 3, 3, 1, 32, 2),
        ('signed5', 5, 3, -1, 16, 2),
        ('quinary13', 13, 5, 1, 8, 2),
        ('glide', 2081751768559, 3, 1, 853, 4),
    ]:
        out.append(run_case(label, n, a, c, N, r))
    N = 64
    xs = [4 * (t + 5) ** 2 + 1 for t in range(N + 2)]
    out.append(
        run_case('quadratic_nonorbit', 101, 3, 1, N, 3, xs, list(range(N + 1)), False)
    )
    path = p.BASE / 'evidence/util/source_mass_controls.py'
    spec = importlib.util.spec_from_file_location('press_products_formal', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    bits = []
    j = 0
    while len(bits) < 34:
        bits += mod.stage(j, 'L4901_k1')['word']
        j += 1
    xs = [2 - b for b in bits[:34]]
    starts = [t for t in range(33) if xs[t] == 1 or xs[t + 1] == 2]
    out.append(run_case('formal_marking', xs[0], 3, 1, 32, 2, xs, starts, False))
    return out

"""Exact block Schur complements, their contents, and the support-cut identity."""
from common import *
from flint import fmpq_mat
from math import lcm
import time

def sub(A, rr, cc):
    if not rr or not cc:
        return fmpq_mat(len(rr), len(cc))
    return fmpq_mat([[A[i, j] for j in cc] for i in rr])

def pivots(A):
    R, rank = A.rref()
    pp = []
    for i in range(rank):
        pp.append(next((j for j in range(R.ncols()) if R[i, j])))
    return pp

def size(A):
    vals = A.entries()
    den = lcm(*(int(x.denominator) for x in vals)) if vals else 1
    content = gcd(*(int(x * den) for x in vals)) if vals else 0
    top = max((abs(int(x * den)) for x in vals), default=0)
    return {'denominator': str(den), 'denominator_log2': log2(den), 'numerator_content': str(abs(content)), 'primitive_max_log2': log2(top // abs(content)) if content else 0}

def run(k, limit):
    tick = time.monotonic()
    T, r, c, b, h = params(k)
    stride = 2 ** k + 1
    eps = M.signs(r)
    rows = list(range(h, T))
    cols = list(range(h + 1))
    A = fmpq_mat(contact_matrix(eps, T, h))
    S = A
    chosen_rows = []
    chosen_cols = []
    history = []
    witness = None
    for a in range(stride):
        if len(history) >= limit:
            break
        rr = [i for i, x in enumerate(rows) if x % stride == a]
        if not rr:
            continue
        candidates = list(range(1, stride)) + [0]
        selected = None
        for bb in candidates:
            cc = [j for j, x in enumerate(cols) if x % stride == bb]
            if len(cc) < len(rr):
                continue
            small = sub(S, rr, cc)
            pp = pivots(small)
            if len(pp) == len(rr):
                selected = (bb, [cc[j] for j in pp])
                break
        if selected is None:
            pp = pivots(sub(S, rr, list(range(len(cols)))))
            require(len(pp) == len(rr), 'blocks: len(pp) == len(rr)')
            selected = (-1, pp)
        bb, cc = selected
        P = sub(S, rr, cc)
        Pi = P.inv()
        keep_r = [i for i in range(len(rows)) if i not in rr]
        keep_c = [j for j in range(len(cols)) if j not in cc]
        left = sub(S, keep_r, cc)
        right = sub(S, rr, keep_c)
        old = sub(S, keep_r, keep_c)
        correction = left * Pi * right
        new = old - correction
        record = {'row_fiber': a, 'column_fiber': bb, 'pivot_size': len(rr), 'pivot_rows': [rows[i] for i in rr], 'pivot_columns': [cols[j] for j in cc], 'pivot_determinant': str(P.det()), 'inverse': size(Pi), 'schur': size(new)}
        newrows = [rows[i] for i in keep_r]
        newcols = [cols[j] for j in keep_c]
        rlookup = {x: i for i, x in enumerate(newrows)}
        clookup = {x: i for i, x in enumerate(newcols)}
        worst = {'rank': 0}
        for aa in range(stride):
            rbase = [x for x in newrows if x % stride == aa and x + stride in rlookup]
            if not rbase:
                continue
            for b2 in range(stride):
                cbase = [x for x in newcols if x % stride == b2 and x + stride in clookup]
                if not cbase:
                    continue
                disp = fmpq_mat([[new[rlookup[x + stride], clookup[y + stride]] - new[rlookup[x], clookup[y]] for y in cbase] for x in rbase])
                dr = disp.rank()
                if dr > worst['rank']:
                    worst = {'rank': dr, 'shape': [len(rbase), len(cbase)], 'row_fiber': aa, 'column_fiber': b2, 'rows': rbase, 'columns': cbase}
        record['max_block_displacement'] = worst
        if not history:
            newrows = [rows[i] for i in keep_r]
            newcols = [cols[j] for j in keep_c]
            for aa in range(stride):
                r2 = [i for i, x in enumerate(newrows) if x % stride == aa]
                if not r2:
                    continue
                for b2 in range(stride):
                    c2 = [j for j, x in enumerate(newcols) if x % stride == b2]
                    if not c2:
                        continue
                    block = sub(new, r2, c2)
                    fill = sub(correction, r2, c2)
                    values = sorted(set(block.entries()))
                    if len(set((abs(x) for x in values))) > 1 and fill.rank() == len(r2):
                        witness = {'row_fiber': aa, 'column_fiber': b2, 'rows': [newrows[i] for i in r2], 'columns': [newcols[j] for j in c2], 'values': [str(x) for x in values], 'fill_rank': fill.rank(), 'shape': [len(r2), len(c2)], 'block': [[str(x) for x in row] for row in block.tolist()]}
                        break
                if witness:
                    break
            require(witness, 'blocks: witness')
        chosen_rows += [rows[i] for i in rr]
        chosen_cols += [cols[j] for j in cc]
        rows = [rows[i] for i in keep_r]
        cols = [cols[j] for j in keep_c]
        S = new
        history.append(record)
    rowmap = [x - h for x in chosen_rows]
    AP = sub(A, rowmap, chosen_cols)
    if rows:
        expected = sub(A, [x - h for x in rows], cols) - sub(A, [x - h for x in rows], chosen_cols) * AP.inv() * sub(A, rowmap, cols)
        require(expected == S, 'blocks: expected == S')
    result = {'k': k, 'T': T, 'stages': history, 'first_closure_failure': witness, 'remaining_shape': [len(rows), len(cols)], 'combined_pivot_det': str(AP.det())}
    if not rows:
        J = -AP.inv() * sub(A, rowmap, cols)
        lifted = []
        vectors = []
        for j in range(len(cols)):
            v = [fmpq(0)] * (h + 1)
            v[cols[j]] = fmpq(1)
            for i, idx in enumerate(chosen_cols):
                v[idx] = J[i, j]
            den = lcm(*(int(x.denominator) for x in v))
            z = [int(x * den) for x in v]
            g = gcd(*z)
            z = [x // g for x in z]
            V = pair_rows([z], eps, T, h)[0]
            require(contact_matrix(eps, T, h) * fmpz_mat([[x] for x in z]) == fmpz_mat(T - h, 1), 'blocks: contact_matrix(eps, T, h) * fmpz_mat([[x] for x in z]) == fmpz_mat(T - h, 1)')
            lifted.append({'denominator_log2': log2(den), 'content': str(g), 'pair_norm_log2': 0.5 * log2(sum((x * x for x in V)))})
            vectors.append(V)
        result['complete_lifts'] = lifted
        pairs = [(fmpq_poly(v[:h + 1]), fmpq_poly(v[h + 1:])) for v in vectors]
        guards = []
        for aa in (3, 5):
            w = fmpq(2 ** (2 * k + 25), aa ** (2 * k + 18))
            selected = None
            for i in range(len(pairs)):
                for j in range(i + 1, len(pairs)):
                    if M.determinant(pairs[i], pairs[j])(w):
                        selected = (i, j)
                        break
                if selected:
                    break
            require(selected, 'blocks: selected')
            margins = {}
            for eta in (1, -1) if aa == 3 else (1,):
                margins[str(eta)] = [M.stage_form(pairs[j], k, M.grade(pairs[j]), True, aa, eta)[0] for j in selected]
            guards.append({'multiplier': aa, 'pair_indices': selected, 'cross_nonzero': True, 'margins': margins})
        result['native_guards'] = guards
    result['seconds'] = time.monotonic() - tick
    (OUTPUT / f'press_blocks_{k}.json').write_text(json.dumps(result))
    summary = {'k': k, 'T': T, 'remaining_shape': result['remaining_shape'], 'seconds': result['seconds'], 'first_closure_failure': {key: val for key, val in witness.items() if key != 'block'}, 'stages': [{'fiber': st['row_fiber'], 'schur_denominator_log2': st['schur']['denominator_log2'], 'max_block_displacement_rank': st['max_block_displacement']['rank']} for st in history]}
    if 'complete_lifts' in result:
        ll = result['complete_lifts']
        summary['lift_norm_range'] = [min((x['pair_norm_log2'] for x in ll)), max((x['pair_norm_log2'] for x in ll))]
        summary['native_guards'] = result['native_guards']
    print(json.dumps(summary), flush=True)

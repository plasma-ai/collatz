"""Exact subfield-interleaving reconstruction of the full contact matrix.

This tests an algebraic block recurrence, not a height estimate.
"""
from common import *

def block_apply(v, sigma, stride, period, inverse_numerator=False):
    out = [0] * len(v)
    for a in range(stride):
        for i in range(period):
            out[i * stride + a] = sum(((sigma[(j - i) % period] - 1 if inverse_numerator else sigma[(i - j) % period]) * v[j * stride + a] for j in range(period)))
    return out

def run(k):
    T, r, c, b, h = params(k)
    mod = M.MODULI[r]
    mult = lambda x, y: M.mul(x, y, mod, r)
    powers = [1]
    for j in range(1, T):
        powers.append(mult(powers[-1], 2))
    qq = 2 ** k
    stride = qq + 1
    period = qq - 1
    beta = powers[stride]
    subpowers = [1]
    for i in range(1, period):
        subpowers.append(mult(subpowers[-1], beta))
    logs = {x: i for i, x in enumerate(subpowers)}

    def fpow(x, n):
        z = 1
        while n:
            if n & 1:
                z = mult(z, x)
            x = mult(x, x)
            n >>= 1
        return z

    def subtrace(x):
        v = 0
        for i in range(k):
            v ^= x
            x = mult(x, x)
        require(v in (0, 1), 'subfield: v in (0, 1)')
        return v
    sigma = [1 - 2 * subtrace(x) for x in subpowers]
    offsets = []
    for j in range(stride):
        relative = powers[j] ^ fpow(powers[j], qq)
        require(fpow(relative, qq) == relative, 'subfield: fpow(relative, qq) == relative')
        if relative == 0:
            require(j == 0, 'subfield: j == 0')
            offsets.append(None)
        else:
            offsets.append(logs[relative])
    clean = M.signs(r, flip=False)
    eps = M.signs(r)

    def formula(t):
        t %= T
        i, j = divmod(t, stride)
        return 1 if j == 0 else sigma[(i + offsets[j]) % period]
    require(all((formula(t) == clean[t] for t in range(T))), 'subfield: all((formula(t) == clean[t] for t in range(T)))')
    ic, jc = divmod(c, stride)
    require((ic, jc) == ((qq - 2) // 2, qq // 2), 'subfield: (ic, jc) == ((qq - 2) // 2, qq // 2)')
    defects = 0
    for i in range(h, T):
        ai, aj = divmod(i, stride)
        for j in range(h + 1):
            bi, bj = divmod(j, stride)
            residue = (aj - bj) % stride
            idx = (ai - bi - (aj < bj)) % period
            val = 1 if residue == 0 else sigma[(idx + offsets[residue]) % period]
            if i - j == c:
                val = -val
                defects += 1
            require(val == eps[i - j], 'subfield: val == eps[i - j]')
    require(defects == T - h, 'subfield: defects == T - h')
    for a in range(stride):
        for bb in range(stride):
            residue = (a - bb) % stride
            shift = None if residue == 0 else (offsets[residue] - (a < bb)) % period
            for i in range(period):
                for j in range(period):
                    factored = 1 if shift is None else sigma[(i - j + shift) % period]
                    require(factored == clean[((i - j) * stride + a - bb) % T], 'subfield: factored == clean[((i - j) * stride + a - bb) % T]')
    data = load_basis(k)
    for pair in data['P']:
        x = pair[:h + 1] + [0] * (T - h - 1)
        z = block_apply(x, sigma, stride, period)
        Ez = block_apply(z, sigma, stride, period, True)
        require(Ez == [qq * v for v in x], 'subfield: Ez == [qq * v for v in x]')
        require(all(v % 2 == 0 for v in Ez), 'integral F equals E divided by two on the transported basis')
        Fz = [v // 2 for v in Ez]
        require(Fz == [(qq // 2) * v for v in x], 'both integral inclusions with scalar p paid')
        Nz = [0] * T
        for a in range(stride):
            diag = -sum((z[j * stride + a] for j in range(period)))
            for i in range(period):
                Nz[i * stride + a] = diag + sum((z[(i + offsets[(a - bb) % stride] - (a < bb)) % period * stride + bb] for bb in range(stride) if bb != a))
        image = [qq * Nz[i] - 2 * clean[c] * Ez[(i - c) % T] for i in range(T)]
        require(all((v == 0 for v in image[h:])), 'subfield: all((v == 0 for v in image[h:]))')
        require(all((v == 0 for v in Ez[h + 1:])), 'subfield: all((v == 0 for v in Ez[h + 1:]))')
        require(sum((v * v for v in z)) <= qq * sum((v * v for v in x)), 'subfield: sum((v * v for v in z)) <= qq * sum((v * v for v in x))')
        require(sum((v * v for v in Ez)) <= qq * qq * sum((v * v for v in z)), 'subfield: sum((v * v for v in Ez)) <= qq * qq * sum((v * v for v in z))')
        rebuilt = pair_rows([Fz[:h+1]], eps, T, h)[0]
        require(sum(v*v for v in rebuilt) <= (qq//2)**2 * (1+(h+1)**2) * sum(v*v for v in z), 'complete restored pair metric bound')
        require(sum(v*v for v in z) <= qq * sum(v*v for v in pair), 'reverse complete pair metric bound')
    print(json.dumps({'k': k, 'T': T, 'subfield_size': qq, 'stride': stride, 'subperiod': period, 'flip_block_coordinate': [ic, jc], 'contact_shape': [T - h, h + 1], 'defect_entries': defects, 'whole_matrix_reconstructed': True, 'whole_clean_factorization_verified': True, 'full_basis_transformed_and_recovered': len(data['P']), 'outer_offsets': offsets}), flush=True)

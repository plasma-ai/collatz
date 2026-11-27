"""Exact affine slices; UNKNOWN solver results are never floors."""
import itertools
import time
from math import ceil, floor, log2
from flint import fmpz_mat
import z3
from util import gaps as st
z3.set_param("parallel.enable", False)
z3.set_param("memory_max_size", 2048)
def data(word):
    total = 0
    values = []
    modulus = 3 ** len(word)
    for i, symbol in enumerate(word):
        total += 1 + (symbol == 'B')
        if symbol == 'B':
            values.append((i, 3 ** i * pow(2, -total, modulus) % modulus))
    return values

def descriptor(word, bound, first, first_sign, last=None, last_sign=None):
    """t= (d/3^first - tau)/3 lies in one affine signed residue set."""
    vals = dict(data(word))
    if not (first in vals and first_sign in (-1, 1)):
        raise ArithmeticError('Certificate obligation failed: first in vals and first_sign in (-1, 1)')
    if last is not None:
        if not (last in vals and last > first and (last_sign in (-1, 1))):
            raise ArithmeticError('Certificate obligation failed: last in vals and last > first and (last_sign in (-1, 1))')
    modulus = 3 ** (len(word) - first - 1)
    unit = vals[first] // 3 ** first
    tau = first_sign * unit % 3
    if not tau in (1, 2):
        raise ArithmeticError('Certificate obligation failed: tau in (1, 2)')
    offset = (first_sign * unit - tau) // 3
    free = []
    for i, a in vals.items():
        if i <= first or (last is not None and i > last):
            continue
        reduced = a // 3 ** (first + 1)
        if i == last:
            offset += last_sign * reduced
        else:
            free.append((i, reduced % modulus))
    upper = (bound // 3 ** first - tau) // 3
    return {'modulus': modulus, 'tau': tau, 'offset': offset % modulus, 'free': free, 'upper': upper}

def corrections(word, source):
    out = {}
    for i, letter in enumerate(word):
        if letter == 'B':
            rem = source % 3
            out[i] = rem if rem <= 1 else -1
        source = st.step(source, letter)
        if not source is not None:
            raise ArithmeticError('Certificate obligation failed: source is not None')
    return out

def validate_small():
    tests = 0
    paired_tests = 0
    for k in range(1, 7):
        for tup in itertools.product('AB', repeat=k):
            word = ''.join(tup)
            pos = [i for i, c in enumerate(word) if c == 'B']
            bound = min(100, 3 ** k - 1)
            for first in pos:
                for sign in (-1, 1):
                    desc = descriptor(word, bound, first, sign)
                    classes = set()
                    for eps in itertools.product((-1, 0, 1), repeat=len(desc['free'])):
                        residue = (desc['offset'] + sum((e * a for e, (_, a) in zip(eps, desc['free'])))) % desc['modulus']
                        for t in range(residue, desc['upper'] + 1, desc['modulus']):
                            d = 3 ** first * (desc['tau'] + 3 * t)
                            if not st.survives(d, word) is not None:
                                raise ArithmeticError('Certificate obligation failed: st.survives(d, word) is not None')
                            actual = corrections(word, d)
                            nz = [i for i in pos if actual[i]]
                            if not (nz[0] == first and actual[first] == sign):
                                raise ArithmeticError('Certificate obligation failed: nz[0] == first and actual[first] == sign')
                            classes.add(d)
                    direct = set()
                    for d in range(1, bound + 1):
                        if st.survives(d, word) is not None:
                            actual = corrections(word, d)
                            nz = [i for i in pos if actual[i]]
                            if nz and nz[0] == first and (actual[first] == sign):
                                direct.add(d)
                    if not classes == direct:
                        raise ArithmeticError('Certificate obligation failed: classes == direct')
                    tests += 1
                    for last in pos:
                        if last <= first:
                            continue
                        for last_sign in (-1, 1):
                            pair = descriptor(word, bound, first, sign, last, last_sign)
                            paired = set()
                            for eps in itertools.product((-1, 0, 1), repeat=len(pair['free'])):
                                residue = (pair['offset'] + sum((e * a for e, (_, a) in zip(eps, pair['free'])))) % pair['modulus']
                                for t in range(residue, pair['upper'] + 1, pair['modulus']):
                                    d = 3 ** first * (pair['tau'] + 3 * t)
                                    if not st.survives(d, word) is not None:
                                        raise ArithmeticError('Certificate obligation failed: st.survives(d, word) is not None')
                                    actual = corrections(word, d)
                                    nz = [i for i in pos if actual[i]]
                                    if not (nz[0] == first and actual[first] == sign):
                                        raise ArithmeticError('Certificate obligation failed: nz[0] == first and actual[first] == sign')
                                    if not (nz[-1] == last and actual[last] == last_sign):
                                        raise ArithmeticError('Certificate obligation failed: nz[-1] == last and actual[last] == last_sign')
                                    paired.add(d)
                            expected = {d for d in direct if max((i for i, e in corrections(word, d).items() if e)) == last and corrections(word, d)[last] == last_sign}
                            if not paired == expected:
                                raise ArithmeticError('Certificate obligation failed: paired == expected')
                            paired_tests += 1
            for d in range(1, bound + 1):
                if st.survives(d, word) is None:
                    continue
                actual = corrections(word, d)
                nz = [i for i in pos if actual[i]]
                if len(nz) >= 2:
                    first, last = (nz[0], nz[-1])
                    desc = descriptor(word, bound, first, actual[first], last, actual[last])
                    t = (d // 3 ** first - desc['tau']) // 3
                    if not (t - desc['offset'] - sum((actual[i] * a for i, a in desc['free']))) % desc['modulus'] == 0:
                        raise ArithmeticError("Certificate obligation failed: (t - desc['offset'] - sum((actual[i] * a for i, a in desc['free']))) % desc['modulus'] == 0")
                    output = st.survives(d, word)
                    exponent = sum((1 + (c == 'B') for c in word[last + 1:]))
                    if not (output % 2 ** exponent == 0 and output // 2 ** exponent % 2 == 1):
                        raise ArithmeticError('Certificate obligation failed: output % 2 ** exponent == 0 and output // 2 ** exponent % 2 == 1')
    return {'first_slices': tests, 'first_last_slices': paired_tests}

def solve(word, bound, first, sign, last=None, last_sign=None, timeout=2000, backend='bv'):
    start = time.monotonic()
    desc = descriptor(word, bound, first, sign, last, last_sign)
    row = {'k': len(word), 'bound': str(bound), 'first': first, 'sign': sign, 'last': last, 'last_sign': last_sign, 'dimension': len(desc['free']) + 1, 'backend': backend}
    if desc['upper'] < 0:
        row.update(verdict='empty', certificate='negative source interval')
        return row
    upper = desc['upper']
    scale = max(1, upper)
    n = len(desc['free']) + 1
    rows = [[desc['modulus']] + [0] * (n - 1)]
    for j, (_, a) in enumerate(desc['free'], 1):
        rr = [a] + [0] * (n - 1)
        rr[j] = scale
        rows.append(rr)
    matrix = fmpz_mat(rows)
    red, trans = matrix.lll(transform=True)
    if not (trans * matrix == red and abs(int(trans.det())) == 1):
        raise ArithmeticError('Certificate obligation failed: trans * matrix == red and abs(int(trans.det())) == 1')
    if not all((int(red[i, j]) % scale == 0 for i in range(n) for j in range(1, n))):
        raise ArithmeticError('Certificate obligation failed: all((int(red[i, j]) % scale == 0 for i in range(n) for j in range(1, n)))')
    unscaled = fmpz_mat([[int(red[i, j]) if j == 0 else int(red[i, j]) // scale for j in range(n)] for i in range(n)])
    inv = unscaled.inv()
    bounds = []
    for i in range(n):
        v = inv[0, i]
        radius = sum((abs(inv[j, i]) for j in range(1, n)))
        left, right = (-desc['offset'] * v, (upper - desc['offset']) * v)
        low, high = (min(left, right) - radius, max(left, right) + radius)
        bounds.append((int(ceil(low)), int(floor(high))))
    row['basis_seconds'] = round(time.monotonic() - start, 3)
    row['empty_coefficient_intervals'] = sum((a > b for a, b in bounds))
    row['fixed_coefficients'] = sum((a == b for a, b in bounds))
    row['max_coefficient_width'] = max((b - a for a, b in bounds))
    if row['empty_coefficient_intervals']:
        row.update(verdict='empty', certificate='exact inverse-box interval')
        return row
    row['enclosing_box_bits'] = round(sum((log2(b - a + 1) for a, b in bounds)), 2)
    if backend == 'lia':
        centers = [(a + b) // 2 for a, b in bounds]
        offset = [desc['offset']] + [0] * (n - 1)
        offset = [offset[j] + sum((centers[i] * int(unscaled[i, j]) for i in range(n))) for j in range(n)]
        solver = z3.Solver()
        solver.set(timeout=timeout)
        cc = [z3.Int(f'c{i}') for i in range(n)]
        vv = [offset[j] + z3.Sum([int(unscaled[i, j]) * cc[i] for i in range(n)]) for j in range(n)]
        solver.add(vv[0] >= 0, vv[0] <= upper)
        for v in vv[1:]:
            solver.add(v >= -1, v <= 1)
        for c, (lo, hi), center in zip(cc, bounds, centers):
            solver.add(c >= lo - center, c <= hi - center)
    else:
        widths = [max(1, (hi - lo).bit_length()) for lo, hi in bounds]
        cc = [z3.BitVec(f't{i}', width) for i, width in enumerate(widths)]
        solver = z3.SolverFor('QF_BV')
        solver.set(timeout=timeout)
        for c, (lo, hi) in zip(cc, bounds):
            solver.add(z3.ULE(c, hi - lo))
        vv, colwidths = ([], [])
        for j in range(n):
            offset = (desc['offset'] if j == 0 else 0) + sum((lo * int(unscaled[i, j]) for i, (lo, _) in enumerate(bounds)))
            radius = abs(offset) + sum((abs(int(unscaled[i, j])) * (hi - lo) for i, (lo, hi) in enumerate(bounds)))
            width = max(max(widths), radius.bit_length() + 2)
            value = z3.BitVecVal(offset, width)
            for i, c in enumerate(cc):
                a = int(unscaled[i, j])
                if a:
                    ext = z3.ZeroExt(width - widths[i], c)
                    value = value + a * ext
            vv.append(value)
            colwidths.append(width)
            solver.add(value >= (0 if j == 0 else -1), value <= (upper if j == 0 else 1))
        row['column_widths'] = {'source': colwidths[0], 'digits_max': max(colwidths[1:], default=0)}
    start = time.monotonic()
    verdict = solver.check()
    row.update(verdict=str(verdict), solve_seconds=round(time.monotonic() - start, 3))
    if verdict == z3.sat:
        model = solver.model()
        t = model.eval(vv[0]).as_long()
        source = 3 ** first * (desc['tau'] + 3 * t)
        if not 1 <= source <= bound:
            raise ArithmeticError('Certificate obligation failed: 1 <= source <= bound')
        output = st.survives(source, word)
        if not output is not None:
            raise ArithmeticError('Certificate obligation failed: output is not None')
        actual = corrections(word, source)
        nonzero = [i for i, e in actual.items() if e]
        if not (nonzero[0] == first and actual[first] == sign):
            raise ArithmeticError('Certificate obligation failed: nonzero[0] == first and actual[first] == sign')
        if last is not None:
            if not (nonzero[-1] == last and actual[last] == last_sign):
                raise ArithmeticError('Certificate obligation failed: nonzero[-1] == last and actual[last] == last_sign')
        row.update(witness=str(source), output=str(output))
    elif verdict == z3.unknown:
        row['reason'] = solver.reason_unknown()
    else:
        row['certificate'] = 'complete integer-box Z3 exclusion, author computation'
    return row

"""Finite exact compatibility of two block cylinders at integral distance."""

BLOCKS = [(2, 4, 0), (3, 5, 1), (4, 6, 5)]


def extend(row, label):
    k, a, tau, word = row
    kk, aa, c = BLOCKS[label]
    nk, na, nt = k + kk, a + aa, 3**kk * tau + (1 << a) * c
    residue = (-nt * pow(3**nk, -1, 1 << na)) % (1 << na)
    return (nk, na, nt, word + str(label)), residue


def pair_tree(delta, depth):
    empty = (0, 0, 0, '')
    rows = [(empty, empty)]
    counts = []
    for _ in range(depth):
        following = []
        for left, right in rows:
            left_extensions = [extend(left, i) for i in range(3)]
            right_extensions = [extend(right, i) for i in range(3)]
            for uu, ru in left_extensions:
                for vv, rv in right_extensions:
                    if (ru + delta - rv) % (1 << min(uu[1], vv[1])) == 0:
                        following.append((uu, vv))
        rows = following
        counts.append(len(rows))
        if not rows:
            break
    return rows, counts


def native_blocks(z, word):
    x = 18 * z + 1
    for letter in word:
        for exponent in (1,) * int(letter) + (2, 2):
            raw = 3 * x + 1
            valuation = (raw & -raw).bit_length() - 1
            if valuation != exponent:
                raise ValueError('shift witness failed native replay')
            x = raw >> exponent
    return x


def finite_shift_checks():
    shifts = sorted(set(range(1, 129)) | {64*t for t in range(1, 65)})
    results = []
    for delta in shifts:
        rows, counts = pair_tree(delta, 6)
        if rows:
            raise ValueError(('unclosed tested shift', delta, counts))
        results.append({'delta': delta, 'counts': counts})
    zero, zero_counts = pair_tree(0, 6)
    if not zero:
        raise ValueError('zero-shift negative control was incorrectly removed')
    witness_rows, _ = pair_tree(13, 4)
    if not witness_rows:
        raise ValueError('the shift-13 four-block witness was lost')
    left, right = witness_rows[0]
    lk, la, lt, lw = left
    rk, ra, rt, rw = right
    lr = (-lt * pow(3**lk, -1, 1 << la)) % (1 << la)
    rr = (-rt * pow(3**rk, -1, 1 << ra)) % (1 << ra)
    modulus = 1 << max(la, ra)
    start = (lr if la >= ra else rr - 13) % modulus
    if start == 0:
        start += modulus
    native_blocks(start, lw)
    native_blocks(start + 13, rw)
    return {'shifts': results, 'zero_counts': zero_counts,
            'witness': {'delta': 13, 'start_z': start, 'left': lw, 'right': rw}}

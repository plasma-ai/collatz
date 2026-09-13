"""Construct clipped partitions and incompatible witnesses for bounded slices.

Only h50, h54 and h55 are admitted. The shared certified-constant derivation
is the sole imported mathematical implementation. Discovery enumerates the
complete finite candidate set; the optimum witnesses are checked separately.
The CLI constructs an object, and does not assert consumer acceptance.
"""

import argparse
from array import array
from bisect import bisect_left
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import time


ADAPTER_REL = Path('collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/util/certified.py')
REVERSE = bytes(int(f'{i:08b}'[::-1], 2) for i in range(256))


def repository_root():
    for candidate in Path(__file__).resolve().parents:
        if (candidate / ADAPTER_REL).is_file():
            return candidate
    raise ValueError('cannot locate the retained constant derivation')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def decimal(value):
    require(type(value) is str and value.isascii() and value.isdecimal(), 'nondecimal integer field')
    require(value == str(int(value)), 'noncanonical decimal integer field')
    return int(value)


def valuation(value):
    require(value > 0, 'valuation of a nonpositive integer')
    return (value & -value).bit_length() - 1


def context(root):
    path = root / ADAPTER_REL
    spec = importlib.util.spec_from_file_location('_p3_clipping_constants', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    raw = module.constants()
    result = {k: int(raw[v]) for k, v in [('K', 'K'), ('A', 'A'), ('F', 'floor_T_prime'), ('L400', 'T_lo_2e400'), ('T220', 'T_lo_2e220')]}
    result['derivation_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    require(result['K'] - 172 >= 3000, 'legal BUDGET depth changed')
    require(2**271 < 3**171, 'BUDGET tail guard failed')
    require(3**33 < 2**53 < 3**34 and 2**20 * 3**33 < result['F'], 'uniform DIP bound through h55 failed')
    return result


def cutoff(c, z):
    q = 1 << 90
    numerator = c['L400'] * (3**z * (q + 1) + (1 << z) * q)
    denominator = (1 << 400) * 3**z * (q + 1)
    return -(-numerator // denominator)


def occupancy(a, m, lower, upper):
    return max(0, (upper - a) // (1 << m) - (lower - a) // (1 << m))


def geometry(c, h):
    require(type(h) is int and h in (50, 54, 55), 'uncommissioned height')
    floor, top = c['F'], c['F'] + (1 << h)
    pinch, kept = [], []
    for z in range(1, top.bit_length() + 1):
        if (1 << z) - 1 > top:
            break
        a, m, edge = (1 << z) - 1, z + 1, cutoff(c, z)
        lower = max(floor, edge - 1)
        np = occupancy(a, m, floor, min(top, edge - 1))
        nk = occupancy(a, m, lower, top)
        pinch.append({'z': z, 'cutoff': str(edge), 'occupancy': str(np)})
        if nk:
            kept.append((z, a, m, lower, top, nk))
    require(sum(int(p['occupancy']) for p in pinch) + sum(k[-1] for k in kept) == 1 << (h - 1), 'PINCH census fails whole odd slice')
    require(sum(k[-1] for k in kept) <= 6_000_000, 'fresh candidate census exceeds cap')
    return pinch, kept


def first_certificate(x, c, jump=True, word=False):
    """Return first legal depth and required bits, optionally its exact word.

    Before the first non-one letter both DIP and BUDGET fail. The jump uses
    this algebraic fact, not a sampled prefix. jump=False checks every block.
    """
    start = valuation(x + 1) - 1 if jump else 0
    y = 3**start * ((x + 1) >> start) - 1 if start else x
    cumulative, debt, power3 = start, 0, 3**(start + 1)
    letters = [1] * start if word else None
    rhs = ((x << 220) - c['T220']) << 100
    for n in range(start + 1, 3001):
        numerator = 3 * y + 1
        letter = valuation(numerator)
        y = numerator >> letter
        cumulative += letter
        debt = 3 * debt + (1 << cumulative) - (1 << n)
        power3 *= 3
        if letters is not None:
            letters.append(letter)
        if y < x:
            return cumulative + 1, n, 'dip', letters
        lhs = (debt << 100) + ((1 << (cumulative - n)) - 1) * ((1 << 100) - 1) * (1 << (n + 1))
        if lhs * c['T220'] > power3 * rhs:
            return cumulative + 1, n, 'budget', letters
    raise ValueError(f'uncertified candidate at the depth cap: {x}')


def first_by_budget_increment(x, c):
    """Check every block using the normalized-budget increment identity.

    This does not use W, the discovery jump, or the discovery acceptance
    expression. The identity is proved in the accompanying mathematical page.
    """
    q = 1 << 100
    y, cumulative, scaled_budget, power3 = x, 0, 0, 3
    rhs = q * ((x << 220) - c['T220'])
    for n in range(1, 3001):
        numerator = 3 * y + 1
        letter = valuation(numerator)
        increment = (((3 * q - 2) << letter) - 6 * (q - 1)) * (1 << cumulative) - (1 << n)
        require(increment >= 0, 'normalized budget decreased')
        scaled_budget = 3 * scaled_budget + increment
        cumulative += letter
        power3 *= 3
        y = numerator >> letter
        if y < x or scaled_budget * c['T220'] > power3 * rhs:
            return cumulative + 1, n
    raise ValueError(f'basis point has no legal certificate: {x}')


def reverse_h(value, h):
    return int.from_bytes(value.to_bytes(8, 'little').translate(REVERSE), 'big') >> (64 - h)


def build(c, h):
    t0 = time.monotonic()
    pinch, kept = geometry(c, h)
    floor, top, mask = c['F'], c['F'] + (1 << h), (1 << h) - 1
    offsets, bits, depths = array('Q'), array('H'), array('H')
    kinds = bytearray()
    buckets = {}
    for z, a, m, lower, upper, count in kept:
        start = a + (((lower - a) // (1 << m)) + 1) * (1 << m)
        require((upper - start) // (1 << m) + 1 == count, 'enumeration/census mismatch')
        for x in range(start, upper + 1, 1 << m):
            b, n, kind, _ = first_certificate(x, c)
            index = len(offsets)
            offsets.append(x - floor)
            bits.append(b)
            depths.append(n)
            kinds.append(kind == 'dip')
            buckets.setdefault(b, array('I')).append(index)
    size = len(offsets)
    require(size == sum(k[-1] for k in kept), 'candidate stream incomplete')
    scan_seconds = time.monotonic() - t0
    print(f'h={h} candidate thresholds complete: {size}, {scan_seconds:.3f}s', flush=True)
    keys = array('Q', (reverse_h((floor + offset) & mask, h) for offset in offsets))
    by_rank = sorted(range(size), key=keys.__getitem__)
    sorted_keys = array('Q', (keys[i] for i in by_rank))
    del keys
    rank = array('I', [0]) * size
    for r, index in enumerate(by_rank):
        rank[index] = r
    successor = array('I', range(size + 1))

    def find(r):
        while successor[r] != r:
            successor[r] = successor[successor[r]]
            r = successor[r]
        return r

    objects, basis = [], []
    for b in sorted(buckets, reverse=True):
        for index in reversed(buckets[b]):
            r = rank[index]
            if find(r) != r:
                continue
            m = min(b, h)
            low_key = (sorted_keys[r] >> (h - m)) << (h - m)
            left = bisect_left(sorted_keys, low_key)
            right = bisect_left(sorted_keys, low_key + (1 << (h - m)))
            upper, members = 0, 0
            r = find(left)
            while r < right:
                j = by_rank[r]
                require(bits[j] <= b, 'greedy order violated')
                upper = max(upper, floor + offsets[j])
                members += 1
                successor[r] = find(r + 1)
                r = successor[r]
            x = floor + offsets[index]
            basis.append(str(offsets[index]))
            measured_b, n, kind, word = first_certificate(x, c, word=True)
            require(measured_b == b and n == depths[index], 'representative reconstruction differs')
            if b >= h:
                require(members == 1, 'width-forced singleton has neighbors')
                lower, upper = x - 1, x
            else:
                lower = max(floor, cutoff(c, valuation(x + 1)) - 1)
            require(len(objects) < 1_000_000, 'object cap reached; construction incomplete')
            objects.append({'a': str(x % (1 << b)), 'm': b, 'word': word, 'lower_exclusive': str(lower), 'upper_inclusive': str(upper), '_kind': kind, '_rep': x})
    require(find(0) == size, 'greedy partition left a candidate')
    # Later coarser supports take an initial interval from each earlier one.
    # Only their upper ends matter; no per-candidate repair is performed here.
    coarser_caps = {}
    for obj in reversed(objects):
        m, a = obj['m'], int(obj['a'])
        lower = int(obj['lower_exclusive'])
        for level, residues in coarser_caps.items():
            if level <= m:
                lower = max(lower, residues.get(a % (1 << level), floor))
        require(lower < obj['_rep'] <= int(obj['upper_inclusive']), 'trimming removed a selected representative')
        obj['lower_exclusive'] = str(lower)
        if m < h:
            coarser_caps.setdefault(m, {})[a] = int(obj['upper_inclusive'])
        obj['occupancy'] = str(occupancy(a, m, lower, int(obj['upper_inclusive'])))
    result = {'format': 'symbolic_prefix_certificates/1' if h != 55 else 'clipped_prefix_partition/unbound',
              'slice': {'h': h, 'lower_exclusive': str(floor), 'upper_inclusive': str(top), 'odd_integers': str(1 << (h - 1))},
              'constants': {k: str(v) for k, v in c.items()}, 'dip': [], 'budget': [], 'pinch': pinch, 'residual': []}
    for obj in objects:
        kind = obj.pop('_kind')
        obj.pop('_rep')
        result[kind].append(obj)
    for kind in ('dip', 'budget'):
        result[kind].sort(key=lambda o: (o['m'], int(o['a']), int(o['lower_exclusive']), int(o['upper_inclusive'])))
    result['totals'] = {kind: str(sum(int(o['occupancy']) for o in result[kind])) for kind in ('dip', 'budget', 'pinch', 'residual')}
    result['totals']['alpha_annotated'] = '0'
    result['conclusion'] = {'residual_occupancy': '0', 'unconditional_exclusion': True}
    stats = {'h': h, 'candidates': size, 'pointwise_dip': sum(kinds), 'pointwise_budget': size - sum(kinds), 'pointwise_letters': sum(depths), 'pointwise_max_depth': max(depths), 'forced_singletons': sum(b >= h for b in bits), 'candidate_scan_seconds': scan_seconds, 'build_seconds': time.monotonic() - t0, 'objects': len(objects), 'singletons': sum(o['occupancy'] == '1' for o in objects), 'letters': sum(len(o['word']) for o in objects), 'max_depth': max(len(o['word']) for o in objects)}
    witness = {'format': 'forced_prefix_incompatible_basis/1', 'h': h, 'offsets': sorted(basis, key=int)}
    return result, witness, stats


def check_upper(c, manifest, allow_unbound=False):
    base_keys = {'format', 'slice', 'constants', 'dip', 'budget', 'pinch', 'residual', 'totals', 'conclusion'}
    require(type(manifest) is dict and base_keys <= manifest.keys(), 'incomplete manifest schema')
    fmt = manifest['format']
    require(fmt in ('symbolic_prefix_certificates/1', 'symbolic_prefix_certificates/2') or (allow_unbound and fmt == 'clipped_prefix_partition/unbound'), 'unsupported manifest format')
    require(set(manifest) == base_keys | ({'input_binding'} if fmt == 'symbolic_prefix_certificates/2' else set()), 'unexpected manifest fields')
    require(type(manifest['slice']) is dict and set(manifest['slice']) == {'h', 'lower_exclusive', 'upper_inclusive', 'odd_integers'}, 'invalid slice schema')
    h = manifest['slice']['h']
    require(type(h) is int and h in (50, 54, 55), 'uncommissioned manifest height')
    require((h == 55) == (fmt != 'symbolic_prefix_certificates/1'), 'format and height disagree')
    floor, top = c['F'], c['F'] + (1 << h)
    require(manifest['slice'] == {'h': h, 'lower_exclusive': str(floor), 'upper_inclusive': str(top), 'odd_integers': str(1 << (h - 1))}, 'slice identity differs')
    if fmt == 'symbolic_prefix_certificates/2':
        binding = manifest['input_binding']
        require(type(binding) is dict and set(binding) == {'metadata_sha256', 'witnesses_sha256', 'metadata_bytes', 'witnesses_bytes', 'records'}, 'invalid input-binding schema')
        for key in ('metadata_sha256', 'witnesses_sha256'):
            value = binding[key]
            require(type(value) is str and len(value) == 64 and all(ch in '0123456789abcdef' for ch in value), 'invalid input-binding digest')
        for key in ('metadata_bytes', 'witnesses_bytes'):
            require(type(binding[key]) is int and binding[key] >= 0, 'invalid input-binding byte count')
        decimal(binding['records'])
    for kind in ('dip', 'budget', 'pinch', 'residual'):
        require(type(manifest[kind]) is list, 'support arrays must be lists')
    pinch, kept = geometry(c, h)
    require(manifest['pinch'] == pinch, 'PINCH entries differ')
    require(manifest['constants'] == {k: str(v) for k, v in c.items()}, 'constant binding differs')
    objects = sorted([(o, kind) for kind in ('dip', 'budget') for o in manifest[kind]], key=lambda pair: pair[0]['m'])
    indexed = {}
    total = 0
    for obj, kind in objects:
        require(type(obj) is dict and set(obj) == {'a', 'm', 'word', 'lower_exclusive', 'upper_inclusive', 'occupancy'}, 'invalid orbit-object schema')
        a, m = decimal(obj['a']), obj['m']
        require(type(m) is int and m >= 1, 'invalid modulus exponent')
        lower, upper = decimal(obj['lower_exclusive']), decimal(obj['upper_inclusive'])
        require(floor <= lower < upper <= top and a % 2 == 1 and 0 < a < 1 << m, 'bad support')
        count = occupancy(a, m, lower, upper)
        require(count == decimal(obj['occupancy']) > 0, 'bad occupancy')
        smallest = a + (((lower - a) // (1 << m)) + 1) * (1 << m)
        largest = a + ((upper - a) // (1 << m)) * (1 << m)
        y, cumulative, offset, debt, power3 = a, 0, 0, 0, 1
        require(type(obj['word']) is list and 1 <= len(obj['word']) <= 3000, 'illegal depth')
        for n, letter in enumerate(obj['word'], 1):
            numerator = 3 * y + 1
            require(type(letter) is int and letter == valuation(numerator), 'word not forced from residue')
            offset = 3 * offset + (1 << cumulative)
            cumulative += letter
            debt = 3 * debt + (1 << cumulative) - (1 << n)
            power3 *= 3
            y = numerator >> letter
        require(m >= cumulative + 1, 'underforced prefix')
        if kind == 'dip':
            require(((1 << cumulative) - power3) * smallest > offset, 'DIP endpoint fails')
        else:
            q = (debt << 100) + ((1 << (cumulative - n)) - 1) * ((1 << 100) - 1) * (1 << (n + 1))
            require(q * c['T220'] > 3 * power3 * (1 << 100) * ((largest << 220) - c['T220']), 'BUDGET endpoint fails')
        z = valuation(smallest + 1)
        require(count == 1 or m >= z + 1, 'support mixes PINCH classes')
        require(smallest >= cutoff(c, z), 'support includes a PINCH member')
        index_m = min(m, h)
        index_a = smallest % (1 << index_m)
        for level, residues in indexed.items():
            if level <= index_m:
                for old_lower, old_upper in residues.get(index_a % (1 << level), []):
                    require(occupancy(a, m, max(old_lower, lower), min(old_upper, upper)) == 0, 'supports overlap')
        indexed.setdefault(index_m, {}).setdefault(index_a, []).append((lower, upper))
        total += count
    require(total == sum(k[-1] for k in kept), 'finite candidate cardinality not covered')
    require(not manifest['residual'], 'this construction requires complete coverage')
    expected_totals = {kind: str(sum(decimal(o['occupancy']) for o in manifest[kind])) for kind in ('dip', 'budget', 'pinch', 'residual')}
    expected_totals['alpha_annotated'] = '0'
    require(manifest['totals'] == expected_totals, 'declared totals differ')
    require(manifest['conclusion'] == {'residual_occupancy': '0', 'unconditional_exclusion': True}, 'complete conclusion differs')
    require(manifest['conclusion']['unconditional_exclusion'] is True, 'complete conclusion must be boolean true')
    return {'objects': len(objects), 'covered': total, 'letters': sum(len(o['word']) for o, _ in objects)}


def check_basis(c, witness):
    require(type(witness) is dict and set(witness) == {'format', 'h', 'offsets'}, 'invalid basis schema')
    require(witness['format'] == 'forced_prefix_incompatible_basis/1', 'wrong basis format')
    h = witness['h']
    require(type(h) is int and h in (50, 54, 55), 'uncommissioned basis height')
    offsets = witness['offsets']
    require(type(offsets) is list and offsets, 'empty or malformed basis')
    values = [decimal(o) for o in offsets]
    require(values == sorted(set(values)), 'basis must be sorted and unique')
    levels = {}
    weight, count = 0, 0
    for offset in values:
        require(0 < offset <= 1 << h and offset % 2 == 0, 'basis outside odd slice')
        x = c['F'] + offset
        require(x >= cutoff(c, valuation(x + 1)), 'basis point lies in PINCH')
        b, n = first_by_budget_increment(x, c)
        weight += n
        count += 1
        if b < h:
            a = x % (1 << b)
            group = levels.setdefault(b, {})
            require(a not in group, 'compatible basis points at the same level')
            group[a] = x
    for b, residues in levels.items():
        for x in residues.values():
            for deeper, other in levels.items():
                if deeper > b:
                    require(x % (1 << deeper) not in other, 'compatible basis points at different levels')
    return {'object_lower_bound': count, 'letter_lower_bound': weight}



def check_pressure(c, witness):
    """Count all isolated vertices once a matched upper proves basis maximality.

    Any isolated vertex belongs to every maximum independent set, since
    otherwise it could be added. Potential neighbors of a basis point x lie
    in its full minimal forced class, clipped to the exact PINCH complement.
    Exhaust that class, or stop at a verified compatible neighbor. Each listed
    isolate forces one singleton regardless of the maximality argument.
    """
    h = witness['h']
    top = c['F'] + (1 << h)
    points = [c['F'] + decimal(offset) for offset in witness['offsets']]
    bounds = {x: first_by_budget_increment(x, c) for x in points}
    width, geometric, isolated, pairs = 0, 0, 0, 0
    literal_blocks = sum(n for _, n in bounds.values())
    maximum_depth = max(n for _, n in bounds.values())
    maximum_bits = max(b for b, _ in bounds.values())
    for x in points:
        b, _ = bounds[x]
        z = valuation(x + 1)
        require(b >= z + 1, 'minimal forced class does not fix exact z')
        lower = max(c['F'], cutoff(c, z) - 1)
        period, residue = 1 << b, x % (1 << b)
        first = residue + ((lower - residue) // period + 1) * period
        count = occupancy(residue, b, lower, top)
        require(count >= 1, 'basis point missing from minimal forced class')
        width += b >= h
        geometric += count == 1
        neighbor = False
        for y in range(first, top + 1, period):
            if y == x:
                continue
            pairs += 1
            require(pairs <= 6_000_000, 'isolation check incomplete at pair cap')
            if y not in bounds:
                bounds[y] = first_by_budget_increment(y, c)
                literal_blocks += bounds[y][1]
            by, _ = bounds[y]
            if (x - y) % (1 << max(b, by)) == 0:
                neighbor = True
                break
        isolated += not neighbor
    return {
        'isolated_vertices': isolated, 'width_forced_singletons': width,
        'minimal_class_singletons': geometric,
        'tested_candidate_pairs': pairs, 'distinct_pointwise_replays': len(bounds),
        'literal_odd_blocks': literal_blocks,
        'maximum_first_depth_in_basis': maximum_depth,
        'maximum_first_bits_in_basis': maximum_bits,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--h', type=int, choices=(50, 54, 55), required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--input-meta', type=Path)
    parser.add_argument('--input-witnesses', type=Path)
    args = parser.parse_args()
    if args.h == 55:
        if args.input_meta is None or args.input_witnesses is None:
            parser.error('h55 requires both explicit immutable input paths')
    elif args.input_meta is not None or args.input_witnesses is not None:
        parser.error('external input paths belong only to the h55 v2 format')
    c = context(repository_root())
    manifest, basis, stats = build(c, args.h)
    upper = check_upper(c, manifest, allow_unbound=True)
    lower = check_basis(c, basis)
    require(upper['objects'] == lower['object_lower_bound'], 'object optimum not attained')
    require(upper['letters'] == lower['letter_lower_bound'], 'letter optimum not attained')
    require(upper['objects'] <= 1_000_000, 'object cap exceeded; no complete object is emitted')
    if args.h == 55:
        metadata = args.input_meta.read_bytes()
        witnesses = args.input_witnesses.read_bytes()
        manifest['format'] = 'symbolic_prefix_certificates/2'
        manifest['input_binding'] = {
            'metadata_sha256': hashlib.sha256(metadata).hexdigest(),
            'witnesses_sha256': hashlib.sha256(witnesses).hexdigest(),
            'metadata_bytes': len(metadata), 'witnesses_bytes': len(witnesses),
            'records': str(upper['covered']),
        }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(manifest, separators=(',', ':')) + '\n').encode()
    require(len(payload) <= 128 * 1024 * 1024, 'manifest byte cap exceeded; no complete object is emitted')
    args.out.write_bytes(payload)
    basis_path = args.out.with_suffix('.basis.json.gz')
    basis_path.write_bytes(gzip.compress((json.dumps(basis, separators=(',', ':')) + '\n').encode(), mtime=0))
    stats.update(upper)
    stats.update(lower)
    stats.update({'manifest_bytes': len(payload), 'basis_bytes': basis_path.stat().st_size, 'manifest_sha256': hashlib.sha256(payload).hexdigest(), 'basis_sha256': hashlib.sha256(basis_path.read_bytes()).hexdigest()})
    print(json.dumps(stats, indent=2), flush=True)


if __name__ == '__main__':
    main()

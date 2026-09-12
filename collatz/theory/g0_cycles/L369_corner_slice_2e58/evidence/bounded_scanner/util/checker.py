"""Separate exact checker: zero-run coverage and direct prefix-sum replay.

No scanner routines, reference enumeration, or reference kill routines are
used. The shared input is the re-executed certified-constant derivation. The
ordered expected stream, rather than a checksum or a declared count, decides
coverage. Each (offset, kind, depth) is sufficient to replay its forced orbit.
"""

import argparse
import gzip
import hashlib
import heapq
import json
import sys
from pathlib import Path

from tools import syr_step

from certified import EXPECTED, FLOOR, K, T220, input_record, require


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f'duplicate JSON key: {key}')
        result[key] = value
    return result


def load_json(path):
    require(path.stat().st_size <= 1_000_000, 'manifest is too large')
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_object)


def zero_run_progressions(inputs):
    """Partition every odd integer by its exact valuation, then apply the pinch.

    Return kept progressions and exact odd/candidate/excluded totals. The upper
    valuation bound is derived from top+1, not an unchecked loop cutoff.
    """
    top = int(inputs['right_inclusive'])
    tlo = int(inputs['constants']['T_lo_2e400'])
    q = 1 << 90
    total_odd = total_candidates = 0
    progressions = []
    for z in range(1, (top + 1).bit_length() + 1):
        modulus, residue = 1 << (z + 1), (1 << z) - 1
        first_all = FLOOR + 1 + (residue - FLOOR - 1) % modulus
        all_count = max(0, (top - first_all) // modulus + 1)
        total_odd += all_count
        den = 3**z * (q + 1)
        numerator = tlo * (den + (q << z))
        denominator = den << 400
        lower = max(FLOOR + 1, (numerator + denominator - 1) // denominator)
        first = lower + (residue - lower) % modulus
        count = max(0, (top - first) // modulus + 1)
        require(count <= all_count, 'kept class exceeds its odd class')
        if count:
            # Check both endpoints of the cutoff directly, independently of ceil.
            def keep(x):
                return 3**z * ((x << 400) - tlo) * (q + 1) >= (1 << z) * tlo * q
            require(keep(first), 'first progression member fails the keep inequality')
            if first - modulus > FLOOR:
                require(not keep(first - modulus), 'cutoff omitted a kept member')
            progressions.append((first, modulus, count))
        total_candidates += count
    require(total_odd == int(inputs['whole_slice_odd_count']),
            'zero-run classes do not partition every odd slice integer')
    require(total_candidates == EXPECTED[inputs['height_log2']],
            'independent zero-run census differs')
    return progressions, total_odd, total_candidates


def ordered_candidates(progressions):
    """Merge disjoint congruence progressions into a strictly ordered stream."""
    queue = list(progressions)
    heapq.heapify(queue)
    while queue:
        x, modulus, count = heapq.heappop(queue)
        yield x
        if count > 1:
            heapq.heappush(queue, (x + modulus, modulus, count - 1))


def band_accounting(inputs):
    """Check every scanner interval against the certified edges and slice."""
    edges = [None, *map(int, inputs['constants']['edges'])]
    top = int(inputs['right_inclusive'])
    result, previous = [], FLOOR
    for r in range(199, 0, -1):
        lo, hi = max(FLOOR, edges[r + 1]), min(top, edges[r])
        if hi <= lo:
            continue
        require(lo == previous, 'band intervals leave a gap or overlap')
        previous = hi
        modulus = 1 << (r + 1)
        result.append({
            'r': r, 'lo_exclusive': str(lo - FLOOR), 'hi_inclusive': str(hi - FLOOR),
            'odd_count': str((hi + 1) // 2 - (lo + 1) // 2),
            'candidate_count': (hi + 1) // modulus - (lo + 1) // modulus,
        })
    require(previous == top, 'band intervals do not reach the slice top')
    return result


def verify_certificate(x, kind, depth, cap):
    """Rewalk with shared canonical map; evaluate the defining sum backwards.

    The C scanner updates P at every step. This checker collects the forced
    valuations, then evaluates the sum defining P directly at the claimed
    depth. It does not ask a kill routine to rediscover an earlier witness.
    """
    require(kind in ('D', 'B'), 'invalid certificate kind or unresolved survivor')
    require(1 <= depth <= cap and depth < K, 'certificate depth outside cap')
    y, c = x, 0
    cumulative = []
    for _ in range(depth):
        y, a = syr_step(y)
        c += a
        cumulative.append(c)
    if kind == 'D':
        require(y < x, 'forged DIP: forced orbit is not below the candidate')
        return
    require(depth <= K - 172, 'BUDGET depth outside tail bound')
    p, power = 0, 1
    for j in range(depth, 0, -1):
        p += power * ((1 << cumulative[j - 1]) - (1 << j))
        power *= 3
    q = 1 << 100
    lhs = (p * q + ((1 << (c - depth)) - 1) * (q - 1) * (1 << (depth + 1))) * T220
    rhs = (3 * power) * q * ((x << 220) - T220)
    require(lhs > rhs, 'forged BUDGET: strict certificate inequality failed')


def decimal(token, maximum_digits):
    require(1 <= len(token) <= maximum_digits and token.isascii() and token.isdecimal(),
            'invalid decimal field')
    require(token == '0' or token[0] != '0', 'noncanonical decimal field')
    return int(token)


def check_case(manifest_path, certificate_path, height_log2):
    """Accept only a complete exact census with every candidate certified."""
    document = load_json(Path(manifest_path))
    require(type(document) is dict and set(document) == {'format', 'input', 'accounting'},
            'wrong manifest structure')
    require(document['format'] == 'L369_BOUNDED_V1', 'unknown manifest format')
    require(type(document['input']) is dict, 'input must be an object')
    cap = document['input'].get('cap')
    inputs = input_record(height_log2, cap)
    require(canonical(document['input']) == canonical(inputs),
            'manifest differs from the requested exact inputs')
    progressions, odd_count, expected_count = zero_run_progressions(inputs)
    expected = iter(ordered_candidates(progressions))
    bands = band_accounting(inputs)
    require(sum(int(b['odd_count']) for b in bands) == odd_count,
            'band and zero-run odd counts differ')
    require(sum(b['candidate_count'] for b in bands) == expected_count,
            'band and zero-run candidate counts differ')
    count = dips = budgets = max_depth = 0
    candidate_digest = hashlib.sha256()
    raw_bytes = 0
    with gzip.open(certificate_path, 'rt', encoding='ascii', newline='') as stream:
        header = stream.readline(1024)
        require(header == f'L369_CERT_V1\t{height_log2}\t{cap}\t{FLOOR}\t{T220}\n',
                'certificate header differs from exact run inputs')
        raw_bytes += len(header)
        while True:
            line = stream.readline(128)
            if not line:
                break
            require(len(line) < 128 and line.endswith('\n'),
                    'overlong or incomplete certificate record')
            raw_bytes += len(line)
            fields = line[:-1].split('\t')
            require(len(fields) == 3, 'certificate needs exactly three fields')
            offset = decimal(fields[0], 20)
            require(0 < offset <= 1 << height_log2, 'out-of-range candidate')
            x = FLOOR + offset
            require(x % 2 == 1, 'candidate is even')
            wanted = next(expected, None)
            require(wanted is not None, 'extra or duplicate candidate after census end')
            require(x == wanted,
                    f'coverage gap, duplicate or order error at record {count + 1}: '
                    f'expected {wanted}, got {x}')
            depth = decimal(fields[2], 4)
            verify_certificate(x, fields[1], depth, cap)
            dips += fields[1] == 'D'
            budgets += fields[1] == 'B'
            count += 1
            max_depth = max(max_depth, depth)
            candidate_digest.update(f'{offset}\n'.encode('ascii'))
    require(next(expected, None) is None, 'coverage gap: certificate stream ended early')
    require(count == expected_count and dips + budgets == count, 'incomplete kill census')
    accounting = {
        'height_log2': height_log2, 'cap': cap, 'bands': bands,
        'candidate_count': count, 'odd_count': str(odd_count),
        'excluded_count': str(odd_count - count), 'DIP': dips, 'BUDGET': budgets,
        'survivors': 0, 'max_depth': max_depth,
    }
    require(canonical(document['accounting']) == canonical(accounting),
            'scanner accounting differs from independent reconstruction')
    require(odd_count - count + dips + budgets == (1 << (height_log2 - 1)),
            'whole-slice exclusion identity failed')
    return {
        'height_log2': height_log2, 'cap': cap, 'candidates': count,
        'odd_count': str(odd_count), 'excluded_count': str(odd_count - count),
        'DIP': dips, 'BUDGET': budgets, 'survivors': 0, 'max_depth': max_depth,
        'candidate_offsets_sha256': candidate_digest.hexdigest(),
        'certificate_uncompressed_bytes': raw_bytes,
        'certificate_compressed_bytes': Path(certificate_path).stat().st_size,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, required=True)
    parser.add_argument('--certificates', type=Path, required=True)
    parser.add_argument('--height-log2', type=int, choices=(50, 54), required=True)
    args = parser.parse_args()
    try:
        result = check_case(args.manifest, args.certificates, args.height_log2)
    except (ValueError, OSError, EOFError, TypeError, KeyError) as error:
        print(f'REJECTED: {error}', file=sys.stderr)
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())

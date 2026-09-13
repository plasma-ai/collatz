"""Exact h55 input replay: dual census, complete stream and integer witnesses.

Exit 0 is a complete D/B input; exit 3 is a complete census containing S;
exit 2 is invalid or incomplete input. No discovery code is imported. A valid
S record gets no exclusion credit, and is not required to be a hard instance.
"""

import argparse
import gzip
import hashlib
import json
import signal
import sys
import zlib
from pathlib import Path

from census import ordered_candidates, zero_classes
from inputs import (F, H, K, MAX_CANDIDATES, ODDS, T220, band_candidates,
                    band_rows, canonical, input_record, require)


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f'duplicate JSON key: {key}')
        obj[key] = value
    return obj


def no_constant(token):
    raise ValueError(f'non-JSON numeric token: {token}')


def load_json(path):
    require(path.stat().st_size <= 1_000_000, 'metadata resource limit')
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_object,
                      parse_constant=no_constant)


def decimal(token, digits):
    require(1 <= len(token) <= digits and token.isascii() and token.isdecimal(),
            'invalid decimal record field')
    require(token == '0' or not token.startswith('0'), 'noncanonical decimal record field')
    return int(token)


def verify_witness(x, kind, depth, cap):
    """Replay exact valuations; evaluate the debt's defining sum, not its update.

    Terms with c_j=j vanish identically and are omitted from the finite sum.
    S means no supplied exclusion and carries no mathematical orbit assertion.
    """
    require(kind in ('D', 'B', 'S'), 'unknown witness kind')
    require(1 <= depth <= cap and depth < K, 'witness depth outside cap/proper cycle')
    if kind == 'S':
        require(depth == cap, 'S must name the supplied cap')
        return 0
    y, cumulative = x, 0
    nonzero_terms = []
    for j in range(1, depth + 1):
        numerator = 3 * y + 1
        valuation = (numerator & -numerator).bit_length() - 1
        require(valuation >= 1, 'odd-to-odd valuation failed')
        y = numerator >> valuation
        cumulative += valuation
        if kind == 'B' and cumulative != j:
            nonzero_terms.append((j, cumulative))
    if kind == 'D':
        require(y < x, 'forged DIP: endpoint is not below candidate')
        return depth
    require(depth <= K - 172, 'BUDGET depth outside tail range')
    debt = sum(3**(depth - j) * ((1 << c) - (1 << j)) for j, c in nonzero_terms)
    guard = 1 << 100
    left = (debt * guard + ((1 << (cumulative - depth)) - 1)
            * (guard - 1) * (1 << (depth + 1))) * T220
    right = 3**(depth + 1) * guard * ((x << 220) - T220)
    require(left > right, 'forged BUDGET: strict inequality failed')
    return depth


def check_case(metadata, witnesses):
    document = load_json(Path(metadata))
    require(type(document) is dict and set(document) == {'format', 'input', 'accounting'},
            'wrong metadata keys')
    require(document['format'] == 'L369_BOUNDED_V2', 'unknown metadata format')
    require(type(document['input']) is dict, 'input must be an object')
    inputs = input_record(document['input'].get('cap'))
    require(canonical(document['input']) == canonical(inputs), 'exact input/schema mismatch')
    rows = zero_classes(inputs)
    require(inputs['expected_candidates'] <= MAX_CANDIDATES, 'candidate resource limit')
    bands = band_rows(inputs['constants'])
    expected = iter(ordered_candidates(rows))
    band_stream = iter(band_candidates(bands))
    count = dips = budgets = survivors = max_depth = walked = raw_bytes = 0
    digest = hashlib.sha256()
    first = last = None
    cap = inputs['cap']
    with gzip.open(witnesses, 'rt', encoding='ascii', newline='') as stream:
        header = stream.readline(1024)
        require(header == f'L369_CERT_V2\t{H}\t{cap}\t{F}\t{T220}\n',
                'witness header mismatch')
        raw_bytes += len(header)
        while True:
            line = stream.readline(128)
            if not line:
                break
            require(len(line) < 128 and line.endswith('\n'), 'truncated or overlong record')
            fields = line[:-1].split('\t')
            require(len(fields) == 3, 'record must have three fields')
            offset = decimal(fields[0], 20)
            require(0 < offset <= 1 << H, 'candidate offset outside h55')
            x = F + offset
            wanted = next(expected, None)
            band_wanted = next(band_stream, None)
            require(wanted is not None and x == wanted == band_wanted,
                    f'candidate coverage/order/boundary mismatch at record {count + 1}')
            depth = decimal(fields[2], 4)
            walked += verify_witness(x, fields[1], depth, cap)
            dips += fields[1] == 'D'
            budgets += fields[1] == 'B'
            survivors += fields[1] == 'S'
            if fields[1] != 'S':
                max_depth = max(max_depth, depth)
            count += 1
            raw_bytes += len(line)
            digest.update(f'{offset}\n'.encode('ascii'))
            if first is None:
                first = offset
            last = offset
    require(next(expected, None) is None and next(band_stream, None) is None,
            'incomplete input: premature witness EOF')
    require(count == inputs['expected_candidates'], 'candidate count mismatch')
    require(dips + budgets + survivors == count, 'witness accounting mismatch')
    account = {
        'height_log2': H, 'cap': cap, 'bands': bands, 'candidate_count': count,
        'odd_count': str(ODDS), 'excluded_count': str(ODDS - count),
        'DIP': dips, 'BUDGET': budgets, 'survivors': survivors, 'max_depth': max_depth,
    }
    require(canonical(document['accounting']) == canonical(account),
            'exact band/accounting/schema mismatch')
    require(sum(row['pinch_count'] for row in rows) == ODDS - count,
            'PINCH occupancy differs from the complete input complement')
    require(ODDS - count + dips + budgets + survivors == ODDS, 'whole-slice partition')
    return {
        'complete_input': True, 'all_candidates_excluded': survivors == 0,
        'height_log2': H, 'cap': cap, 'candidates': count,
        'odd_count': str(ODDS), 'pinch_count': str(ODDS - count),
        'DIP': dips, 'BUDGET': budgets, 'survivors': survivors,
        'residual_occupancy': str(survivors), 'max_depth': max_depth,
        'first_offset': str(first), 'last_offset': str(last),
        'candidate_offsets_sha256': digest.hexdigest(),
        'witness_uncompressed_bytes': raw_bytes,
        'witness_stored_bytes': Path(witnesses).stat().st_size,
        'metadata_bytes': Path(metadata).stat().st_size, 'odd_steps_replayed': walked,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, required=True)
    parser.add_argument('--certificates', type=Path, required=True)
    parser.add_argument('--timeout', type=int, default=3600)
    args = parser.parse_args()
    if not 1 <= args.timeout <= 3600:
        parser.error('--timeout must be an integer from 1 through 3600')

    def expired(_signum, _frame):
        raise TimeoutError('checker deadline; input acceptance incomplete')

    signal.signal(signal.SIGALRM, expired)
    signal.alarm(args.timeout)
    try:
        result = check_case(args.manifest, args.certificates)
        print(json.dumps(result, sort_keys=True), flush=True)
        return 3 if result['survivors'] else 0
    except (ValueError, OSError, EOFError, TypeError, KeyError, OverflowError, zlib.error) as error:
        print(f'INCOMPLETE OR INVALID: {error}', file=sys.stderr)
        return 2
    finally:
        signal.alarm(0)


if __name__ == '__main__':
    sys.exit(main())

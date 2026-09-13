"""Discriminating author controls against the actual h55 input checker.

Malformed fixtures are deliberately short: their first error is checked, not
treated as a positive production input. Complete acceptance is supplied by the
real retained pair. These are author checks and confer no verification tier.
"""

import copy
import gzip
import json
import zlib
from pathlib import Path

from census import compare_streams, zero_classes
from checker import check_case, load_json
from inputs import F, SCANNER, band_candidates, band_rows, input_record, require


def compress(path, data):
    with path.open('wb') as file:
        with gzip.GzipFile(filename='', fileobj=file, mode='wb', mtime=0) as stream:
            stream.write(data)


def checker_controls(metadata, witnesses, directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    document = load_json(Path(metadata))
    inputs = input_record(document['input']['cap'])
    require(inputs['cap'] == 3000, 'planted controls use the retained cap-3000 case')
    with gzip.open(witnesses, 'rt', encoding='ascii', newline='') as stream:
        prefix = [stream.readline() for _ in range(4)]
    require(all(prefix), 'controls need the real first three records')
    offset = prefix[1].split('\t')[0]
    classes = zero_classes(inputs)
    row = next(row for row in reversed(classes)
               if row['candidate_count'] > 1
               and int(row['first_kept']) - int(row['modulus']) > F)
    excluded = int(row['first_kept']) - int(row['modulus'])
    lower, z = int(inputs['constants']['T_lo_2e400']), row['z']
    require(F < excluded <= int(inputs['right_inclusive']), 'fault neighbor outside slice')
    require(3**z * ((excluded << 400) - lower) * ((1 << 90) + 1)
            < (1 << z) * lower * (1 << 90), 'fault neighbor is not PINCH-excluded')
    variants = {
        'omitted_first': ([prefix[0], *prefix[2:]], 'coverage/order/boundary'),
        'duplicate_first': ([prefix[0], prefix[1], prefix[1], prefix[3]], 'coverage/order/boundary'),
        'premature_eof': (prefix[:3], 'premature witness EOF'),
        'wrong_pinch_neighbor': ([prefix[0], f'{excluded - F}\tB\t1\n'], 'coverage/order/boundary'),
        'even_offset': ([prefix[0], '1\tB\t1\n'], 'coverage/order/boundary'),
        'out_of_slice': ([prefix[0], f'{(1 << 55) + 2}\tB\t1\n'], 'outside h55'),
        'forged_dip': ([prefix[0], f'{offset}\tD\t1\n'], 'forged DIP'),
        'forged_budget': ([prefix[0], f'{offset}\tB\t1\n'], 'forged BUDGET'),
        'depth_zero': ([prefix[0], f'{offset}\tB\t0\n'], 'depth outside'),
        'depth_over_cap': ([prefix[0], f'{offset}\tB\t3001\n'], 'depth outside'),
        'unknown_kind': ([prefix[0], f'{offset}\tX\t1\n'], 'unknown witness kind'),
        'survivor_wrong_cap': ([prefix[0], f'{offset}\tS\t2999\n'], 'S must name'),
        'survivor_incomplete': ([prefix[0], f'{offset}\tS\t3000\n'], 'premature witness EOF'),
        'leading_zero': ([prefix[0], f'0{offset}\tB\t1\n'], 'noncanonical'),
        'missing_newline': ([prefix[0], prefix[1].rstrip('\n')], 'truncated or overlong'),
        'wrong_header': ([prefix[0].replace('L369_CERT_V2', 'L369_CERT_V1')], 'header mismatch'),
    }
    findings = []

    def rejected(name, manifest, certificates, reason):
        try:
            check_case(manifest, certificates)
        except (ValueError, OSError, EOFError, zlib.error) as error:
            require(reason in str(error), f'{name} failed for the wrong reason: {error}')
            findings.append({'fault': name, 'rejection': str(error)})
        else:
            raise ValueError(f'planted invalid input accepted: {name}')

    for name, (lines, reason) in variants.items():
        path = directory / f'{name}.tsv.gz'
        compress(path, ''.join(lines).encode('ascii'))
        rejected(name, metadata, path, reason)
    for name, change in (
            ('changed_upper', lambda d: d['input'].__setitem__('right_inclusive', str(int(d['input']['right_inclusive']) - 2))),
            ('changed_census', lambda d: d['input'].__setitem__('expected_candidates', d['input']['expected_candidates'] - 1)),
            ('changed_height', lambda d: d['input'].__setitem__('height_log2', 54)),
            ('changed_constant', lambda d: d['input']['constants'].__setitem__('keep_slack_bits', 89)),
            ('numeric_type', lambda d: d['input'].__setitem__('height_log2', 55.0))):
        bad = copy.deepcopy(document)
        change(bad)
        path = directory / f'{name}.json'
        path.write_text(json.dumps(bad) + '\n')
        rejected(name, path, witnesses, 'input/schema mismatch')
    for cap in (0, 3001, True):
        bad = copy.deepcopy(document)
        bad['input']['cap'] = cap
        path = directory / f'bad_cap_{cap}.json'
        path.write_text(json.dumps(bad) + '\n')
        rejected(f'bad_cap_{cap}', path, witnesses, 'cap must be an integer')
    path = directory / 'duplicate_key.json'
    path.write_text('{"format":"L369_BOUNDED_V2",' + Path(metadata).read_text()[1:])
    rejected('duplicate_key', path, witnesses, 'duplicate JSON key')
    truncated = directory / 'truncated_gzip.tsv.gz'
    compress(truncated, ''.join(prefix).encode('ascii'))
    truncated.write_bytes(truncated.read_bytes()[:-8])
    rejected('truncated_gzip', metadata, truncated, 'end-of-stream')
    invalid_deflate = directory / 'invalid_deflate.tsv.gz'
    # A valid gzip header followed by DEFLATE's reserved block type (BTYPE=3).
    invalid_deflate.write_bytes(b'\x1f\x8b\x08\x00' + b'\x00' * 4 + b'\x00\xff'
                               + b'\x07' + b'\x00' * 8)
    rejected('invalid_deflate', metadata, invalid_deflate, 'invalid block type')

    # A changed cutoff in the independently computed expected stream must fail
    # against unchanged band enumeration, even without consulting TSV data.
    omitted = copy.deepcopy(classes)
    changed = omitted[row['z'] - 1]
    changed['first_kept'] = str(int(changed['first_kept']) + int(changed['modulus']))
    changed['candidate_count'] -= 1
    try:
        compare_streams(band_candidates(band_rows(inputs['constants'])), omitted, F)
    except ValueError as error:
        require('stream differs' in str(error), 'wrong cutoff census fault reason')
        findings.append({'fault': 'raised_class_cutoff', 'rejection': str(error),
                         'z': row['z'], 'omitted_offset': str(int(row['first_kept']) - F)})
    else:
        raise ValueError('raised class cutoff escaped literal stream comparison')
    (directory / 'controls.json').write_text(json.dumps(findings, indent=2) + '\n')
    return findings


def legacy_prefixes(witnesses):
    """The deterministic cap-3000 discovery preserves both old witness prefixes.

    This is a fixture regression, not a fresh acceptance of either old claim.
    The new checker separately establishes the h55 whole-stream property.
    """
    results = []
    for h, expected_count in ((50, 332), (54, 581384)):
        count = 0
        with gzip.open(witnesses, 'rb') as current, gzip.open(
                SCANNER / 'assets' / f'case_2e{h}.tsv.gz', 'rb') as legacy:
            current.readline()
            legacy.readline()
            for line in legacy:
                require(current.readline() == line, f'legacy h{h} prefix changed at {count + 1}')
                count += 1
            require(count == expected_count, f'legacy h{h} fixture count differs')
            next_line = current.readline()
            require(next_line and int(next_line.split(b'\t')[0]) > 1 << h,
                    f'new input adds an unexpected h{h} prefix member')
        results.append({'h': h, 'literal_witness_prefix_records': count})
    return results

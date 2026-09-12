"""Planted-input author controls against the actual standalone checker."""

import copy
import gzip
import json
from pathlib import Path

from checker import check_case, load_json
from certified import require


def compress(path, content):
    """Deterministic gzip without a filename or time in its header."""
    with path.open('wb') as raw:
        with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as stream:
            stream.write(content)


def checker_controls(manifest_path, certificate_path, directory):
    """All mutations retain ordinary metadata; no hash check masks the attack."""
    directory.mkdir(parents=True, exist_ok=True)
    original = load_json(Path(manifest_path))
    require(original['input']['height_log2'] == 50, 'controls require complete 2^50')
    with gzip.open(certificate_path, 'rt', encoding='ascii', newline='') as stream:
        lines = stream.readlines()
    require(len(lines) == 333, 'controls need 332 records plus the header')
    offset = lines[1].split('\t')[0]
    variants = {
        'drop_last': lines[:-1],
        'duplicate_last': [*lines, lines[-1]],
        'drop_and_duplicate_same_count': [lines[0], lines[1], lines[1], *lines[3:]],
        'out_of_range': [lines[0], f'{(1 << 50) + 2}\tD\t1\n', *lines[2:]],
        'non_candidate_in_range': [lines[0], '2\tD\t1\n', *lines[2:]],
        'forged_dip': [lines[0], f'{offset}\tD\t1\n', *lines[2:]],
        'forged_budget': [lines[0], f'{offset}\tB\t1\n', *lines[2:]],
        'depth_zero': [lines[0], f'{offset}\tB\t0\n', *lines[2:]],
        'depth_past_cap': [lines[0], f'{offset}\tB\t3001\n', *lines[2:]],
        'unknown_kind': [lines[0], f'{offset}\tX\t1\n', *lines[2:]],
        'empty': [],
        'trailing_junk': [*lines, 'junk\n'],
    }
    findings = []
    for name, records in variants.items():
        target = directory / f'{name}.tsv.gz'
        compress(target, ''.join(records).encode('ascii'))
        try:
            check_case(manifest_path, target, 50)
        except (ValueError, OSError, EOFError) as error:
            findings.append({'mutation': name, 'rejected': str(error)})
        else:
            raise ValueError(f'checker accepted planted bad input: {name}')
    # Input metadata must not shrink the consumer's requested domain.
    bad = copy.deepcopy(original)
    bad['input']['right_inclusive'] = str(int(bad['input']['right_inclusive']) - 2)
    target = directory / 'changed_domain.json'
    target.write_text(json.dumps(bad) + '\n')
    try:
        check_case(target, certificate_path, 50)
    except ValueError as error:
        findings.append({'mutation': 'changed_domain', 'rejected': str(error)})
    else:
        raise ValueError('checker accepted a changed domain')
    # A truncated compressed member must not be silently treated as valid EOF.
    target = directory / 'truncated_gzip.tsv.gz'
    target.write_bytes(Path(certificate_path).read_bytes()[:-8])
    try:
        check_case(manifest_path, target, 50)
    except (ValueError, OSError, EOFError) as error:
        findings.append({'mutation': 'truncated_gzip', 'rejected': str(error)})
    else:
        raise ValueError('checker accepted a truncated gzip member')
    return findings

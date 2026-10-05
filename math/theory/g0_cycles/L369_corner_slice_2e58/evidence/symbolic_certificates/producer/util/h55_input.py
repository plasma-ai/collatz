"""Exact h55 input checks from the public contract and numerical premise.

No H or separate symbolic-checker implementation is imported. Preflight binds
bytes and checks metadata/censuses; acceptance additionally reads every record,
matches two separately generated streams and replays every supplied D/B witness.
"""

from dataclasses import dataclass
import gzip
import hashlib
import heapq
import json
from pathlib import Path
import re
import zlib

from .arithmetic import (
    CAP, budget_passes, depth_violations, first_member, occupancy, recompute,
    require,
)


HEIGHT = 55
CANDIDATE_LIMIT = 6000000
OBJECT_LIMIT = 1000000
MANIFEST_BYTE_LIMIT = 128 * 1024 * 1024
DECIMAL = re.compile(r'0|[1-9][0-9]*')


def exact_equal(actual, expected):
    """Recursive value AND type equality; JSON booleans never equal counts."""
    if type(actual) is not type(expected):
        return False
    if type(expected) is dict:
        return (actual.keys() == expected.keys()
                and all(exact_equal(actual[key], value) for key, value in expected.items()))
    if type(expected) is list:
        return (len(actual) == len(expected)
                and all(exact_equal(a, b) for a, b in zip(actual, expected)))
    return actual == expected


def read_json_bytes(data):
    def pairs(rows):
        result = {}
        for key, value in rows:
            require(key not in result, f'duplicate metadata key {key}')
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError(f'non-JSON metadata numeric constant {value}')

    return json.loads(data.decode('utf-8'), object_pairs_hook=pairs,
                      parse_constant=invalid_constant)


def file_identity(path):
    digest = hashlib.sha256()
    size = 0
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            digest.update(block)
            size += len(block)
    return size, digest.hexdigest()


@dataclass(frozen=True)
class Geometry:
    upper: int
    odd: int
    candidates: int
    pinched: int
    bands: tuple
    progressions: tuple


def geometry(context):
    """Count the entire slice twice before any candidate orbit is walked."""
    upper = context.F + (1 << HEIGHT)
    odd = 1 << (HEIGHT - 1)
    bands = []
    boundary = context.F
    for r in range(200, 0, -1):
        lower = max(context.F, context.edges[r + 1])
        right = min(upper, context.edges[r])
        if right <= lower:
            continue
        require(lower == boundary, 'clipped bands do not tile the slice')
        boundary = right
        bands.append({
            'r': r, 'lo_exclusive': str(lower - context.F),
            'hi_inclusive': str(right - context.F),
            'odd_count': str(occupancy(1, 1, lower, right)),
            'candidate_count': occupancy((1 << (r + 1)) - 1, r + 1, lower, right),
        })
    require(boundary == upper and sum(int(b['odd_count']) for b in bands) == odd,
            'band occupancy does not equal the entire odd slice')

    progressions = []
    whole = kept = 0
    for z in range(1, (upper + 1).bit_length()):
        a, m = (1 << z) - 1, z + 1
        require(a <= upper, 'exact-z bound exceeds the slice top')
        whole += occupancy(a, m, context.F, upper)
        cutoff = context.cutoff(z)
        lower = max(context.F, cutoff - 1)
        first = first_member(a, m, lower)
        previous = first - (1 << m)
        require(context.keep(z, first), 'first aligned kept member fails PINCH inequality')
        if context.F < previous <= upper:
            require(not context.keep(z, previous), 'PINCH predecessor should be excluded')
        size = occupancy(a, m, lower, upper)
        kept += size
        if size:
            progressions.append((first, 1 << m, size))
    require(whole == odd, 'exact-z classes do not exhaust the odd slice')
    require(kept == sum(b['candidate_count'] for b in bands),
            'band and exact-z candidate counts differ')
    require(0 < kept <= CANDIDATE_LIMIT,
            f'exact input candidate count must be in 1..{CANDIDATE_LIMIT} before orbit work')
    return Geometry(upper, odd, kept, odd - kept, tuple(bands), tuple(progressions))


def z_candidates(domain):
    """Merge disjoint exact-z progressions to increasing absolute integers."""
    heap = [(first, period, size) for first, period, size in domain.progressions]
    heapq.heapify(heap)
    previous = 0
    while heap:
        x, period, size = heapq.heappop(heap)
        require(previous < x <= domain.upper, 'exact-z stream is not increasing in slice')
        previous = x
        yield x
        if size > 1:
            heapq.heappush(heap, (x + period, period, size - 1))


def band_candidates(domain, floor):
    """Enumerate the independently counted band congruences in interval order."""
    for band in domain.bands:
        m = band['r'] + 1
        lower = floor + int(band['lo_exclusive'])
        right = floor + int(band['hi_inclusive'])
        first = first_member((1 << m) - 1, m, lower)
        yield from range(first, right + 1, 1 << m)


@dataclass(frozen=True)
class InputCase:
    metadata_path: Path
    witnesses_path: Path
    metadata: dict
    binding: dict
    domain: Geometry


def preflight(metadata_path, witnesses_path, context):
    """Bind complete file bytes and metadata; this alone is NOT acceptance."""
    metadata_path, witnesses_path = Path(metadata_path), Path(witnesses_path)
    data = metadata_path.read_bytes()
    metadata = read_json_bytes(data)
    require(type(metadata) is dict and set(metadata) == {'format', 'input', 'accounting'},
            'h55 metadata must have exactly format,input,accounting')
    require(metadata['format'] == 'L369_BOUNDED_V2', 'wrong h55 metadata format')
    inputs = metadata['input']
    require(type(inputs) is dict, 'metadata input must be an object')
    cap = inputs.get('cap')
    require(type(cap) is int and 1 <= cap <= CAP and cap <= context.K - 172,
            'h55 input cap must be an integer from 1 through 3000')
    domain = geometry(context)
    expected_input = {
        'map': 'shortcut_T', 'depth_unit': 'odd_to_odd_blocks',
        'height_log2': HEIGHT, 'height': str(1 << HEIGHT), 'cap': cap,
        'left_exclusive': str(context.F), 'right_inclusive': str(domain.upper),
        'whole_slice_odd_count': str(domain.odd), 'expected_candidates': domain.candidates,
        'constants': context.reference,
    }
    require(exact_equal(inputs, expected_input), 'h55 metadata input differs from exact domain/constants')
    accounting = metadata['accounting']
    require(type(accounting) is dict, 'metadata accounting must be an object')
    counts = {}
    for key in ('DIP', 'BUDGET', 'survivors', 'max_depth'):
        value = accounting.get(key)
        require(type(value) is int and value >= 0, f'accounting {key} must be a nonnegative integer')
        counts[key] = value
    require(counts['DIP'] + counts['BUDGET'] + counts['survivors'] == domain.candidates,
            'metadata D/B/S totals differ from complete candidate count')
    if counts['DIP'] or counts['BUDGET']:
        require(1 <= counts['max_depth'] <= cap, 'metadata maximum D/B depth is outside its cap')
    else:
        require(counts['max_depth'] == 0, 'metadata maximum D/B depth must be zero without D/B witnesses')
    expected_accounting = {
        'height_log2': HEIGHT, 'cap': cap, 'bands': list(domain.bands),
        'candidate_count': domain.candidates, 'odd_count': str(domain.odd),
        'excluded_count': str(domain.pinched), **counts,
    }
    require(exact_equal(accounting, expected_accounting), 'h55 metadata full band/accounting fields differ')
    witness_size, witness_digest = file_identity(witnesses_path)
    binding = {
        'metadata_sha256': hashlib.sha256(data).hexdigest(),
        'witnesses_sha256': witness_digest, 'metadata_bytes': len(data),
        'witnesses_bytes': witness_size, 'records': str(domain.candidates),
    }
    return InputCase(metadata_path, witnesses_path, metadata, binding, domain)


class HashingReader:
    """Hash exactly the stored bytes read by the forward gzip decoder."""

    def __init__(self, raw):
        self.raw = raw
        self.digest = hashlib.sha256()
        self.size = 0

    def read(self, size=-1):
        data = self.raw.read(size)
        self.digest.update(data)
        self.size += len(data)
        return data


def verify_stream(case, context, members=None):
    """Check literal complete streams and witnesses; optionally consume supports.

    ``members`` maps every already-validated symbolic member to dip/budget/
    residual. Its complete consumption verifies membership including S records;
    S can be in a certified support only after the symbolic certificate passed.
    """
    cap = case.metadata['input']['cap']
    counts = {'DIP': 0, 'BUDGET': 0, 'survivors': 0, 'max_depth': 0}
    names = {'D': 'DIP', 'B': 'BUDGET', 'S': 'survivors'}
    matrix = {k: {v: 0 for v in ('dip', 'budget', 'residual')} for k in names}
    expected_bands = iter(band_candidates(case.domain, context.F))
    records = walked_steps = decompressed_bytes = 0
    header = f'L369_CERT_V2\t55\t{cap}\t{context.F}\t{context.T220}\n'.encode('ascii')
    try:
        with case.witnesses_path.open('rb') as raw:
            hashed = HashingReader(raw)
            with gzip.GzipFile(fileobj=hashed, mode='rb') as stream:
                actual_header = stream.readline(512)
                require(actual_header == header, 'wrong h55 witness header')
                decompressed_bytes += len(actual_header)
                for expected in z_candidates(case.domain):
                    require(next(expected_bands, None) == expected,
                            'band and exact-z streams differ before witness acceptance')
                    line = stream.readline(128)
                    require(line.endswith(b'\n'), 'missing, oversized or unterminated h55 record')
                    decompressed_bytes += len(line)
                    fields = line[:-1].decode('ascii').split('\t')
                    require(len(fields) == 3 and DECIMAL.fullmatch(fields[0]) is not None
                            and fields[1] in names and DECIMAL.fullmatch(fields[2]) is not None,
                            'malformed or noncanonical h55 record')
                    offset, kind, depth = int(fields[0]), fields[1], int(fields[2])
                    require(offset == expected - context.F,
                            f'h55 offset {offset} differs from next complete candidate {expected - context.F}')
                    require(1 <= depth <= cap, 'h55 witness depth exceeds the stated input cap')
                    if kind == 'S':
                        require(depth == cap, 'S record depth must equal the input cap')
                    else:
                        mode = 'dip' if kind == 'D' else 'budget'
                        require(not depth_violations(mode, depth, context.K, cap),
                                'h55 witness violates a legal proper-cycle/tail depth')
                        data = recompute(expected, depth)
                        walked_steps += depth
                        if kind == 'D':
                            require(data.y < expected, 'h55 D witness does not dip at its stated depth')
                        else:
                            require(budget_passes(expected, depth, data.c, data.W,
                                                  data.power3, context.T220),
                                    'h55 B witness fails the exact budget inequality')
                    if members is not None:
                        support_kind = members.pop(expected, None)
                        require(support_kind in matrix[kind], 'h55 candidate lacks a validated symbolic support')
                        matrix[kind][support_kind] += 1
                    counts[names[kind]] += 1
                    if kind != 'S':
                        counts['max_depth'] = max(counts['max_depth'], depth)
                    records += 1
                require(next(expected_bands, None) is None, 'band stream has trailing candidates')
                require(stream.readline(128) == b'', 'h55 witness stream has trailing records or bytes')
            require(hashed.size == case.binding['witnesses_bytes']
                    and hashed.digest.hexdigest() == case.binding['witnesses_sha256'],
                    'witness bytes consumed by gzip differ from the input binding')
    except (OSError, EOFError, UnicodeError, zlib.error) as error:
        raise ValueError(f'h55 witness I/O or decoding failure: {error}') from error
    require(records == case.domain.candidates, 'h55 input stream is incomplete')
    require(members is None or not members, 'symbolic supports contain unwitnessed candidates')
    for key, value in counts.items():
        require(value == case.metadata['accounting'][key], f'input accounting {key} differs from replay')
    # Detect a changing metadata path; all acceptance used the initially bound bytes.
    meta_size, meta_digest = file_identity(case.metadata_path)
    require(meta_size == case.binding['metadata_bytes']
            and meta_digest == case.binding['metadata_sha256'], 'h55 metadata changed during replay')
    return {'records': records, 'input_counts': counts, 'membership': matrix,
            'witness_odd_steps': walked_steps, 'decompressed_witness_bytes': decompressed_bytes}

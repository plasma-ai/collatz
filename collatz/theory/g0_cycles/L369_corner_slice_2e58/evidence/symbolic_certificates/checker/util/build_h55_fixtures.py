"""Construct self-made real-domain h55 controls, without producer inputs.

The input pair supplies a complete candidate stream of uncredited S records;
constructing it performs no orbit search. A separate binary cylinder refinement
can certify its members uniformly. A bounded pilot retains every unprocessed
support as residual, so its output is still an exhaustive partition.
"""

from __future__ import annotations

import argparse
import copy
import gzip
import hashlib
import json
import sys
import tempfile
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import chain, islice
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

import check
from util import build_fixtures


def encode(value):
    return (json.dumps(value, separators=(',', ':'), ensure_ascii=True) + '\n').encode(
        'ascii'
    )


def own_geometry(constants):
    """Construct bands and exact-z counts using the fixture's Fraction cutoff."""
    F, top = constants.F, constants.F + 2**55
    classes, count, odd_total = [], 0, 0
    z = 1
    while 2**z - 1 <= top:
        theta = build_fixtures.cutoff(z, constants.L400)
        period, a = 2 ** (z + 1), 2**z - 1
        lo = max(F, theta - 1)
        first = lo + 1 + (a - lo - 1) % period
        size = 0 if first > top else (top - first) // period + 1
        classes.append((z, lo, top, size))
        count += size
        odd_total += build_fixtures.progression(a, z + 1, F, top)
        z += 1
    if odd_total != 2**54 or count > 6_000_000:
        raise ValueError('invalid or excessive fixture geometry')
    rows, streams = [], []
    for r in reversed(range(1, 200)):
        lo, hi = max(F, constants.edges[r]), min(top, constants.edges[r - 1])
        if lo < hi:
            period = 2 ** (r + 1)
            first = lo + (-1 - lo) % period
            if first == lo:
                first += period
            n = 0 if first > hi else 1 + (hi - first) // period
            rows.append(
                {
                    'r': r,
                    'lo_exclusive': str(lo - F),
                    'hi_inclusive': str(hi - F),
                    'odd_count': str((hi - 1) // 2 - (lo - 1) // 2),
                    'candidate_count': n,
                }
            )
            streams.append(range(first, hi + 1, period))
    if sum(row['candidate_count'] for row in rows) != count:
        raise ValueError('fixture census geometries disagree')
    return classes, rows, streams, count


def write_input(destination, constants, rows, streams, count, cap=3000):
    """Supply no pointwise exclusion: all records are S at the declared cap."""
    witnesses = destination / 'case_2e55.tsv.gz'
    written = 0
    with witnesses.open('wb') as raw:
        with gzip.GzipFile(
            filename='', fileobj=raw, mode='wb', mtime=0, compresslevel=9
        ) as out:
            out.write(
                f'L369_CERT_V2\t55\t{cap}\t{constants.F}\t{constants.T220}\n'.encode(
                    'ascii'
                )
            )
            for progression in streams:
                # Batching changes no record boundary or candidate order.
                block = []
                for x in progression:
                    block.append(f'{x - constants.F}\tS\t{cap}\n')
                    written += 1
                    if len(block) == 8192:
                        out.write(''.join(block).encode('ascii'))
                        block.clear()
                if block:
                    out.write(''.join(block).encode('ascii'))
    if written != count:
        raise ValueError('fixture input did not exhaust its candidate census')
    inputs = {
        'map': 'shortcut_T',
        'depth_unit': 'odd_to_odd_blocks',
        'height_log2': 55,
        'height': str(2**55),
        'cap': cap,
        'left_exclusive': str(constants.F),
        'right_inclusive': str(constants.F + 2**55),
        'whole_slice_odd_count': str(2**54),
        'expected_candidates': count,
        'constants': constants.parameters,
    }
    accounting = {
        'height_log2': 55,
        'cap': cap,
        'bands': rows,
        'candidate_count': count,
        'odd_count': str(2**54),
        'excluded_count': str(2**54 - count),
        'DIP': 0,
        'BUDGET': 0,
        'survivors': count,
        'max_depth': 0,  # no D/B witnesses are supplied by this input
    }
    metadata = destination / 'case_2e55.json'
    metadata.write_bytes(
        encode({'format': 'L369_BOUNDED_V2', 'input': inputs, 'accounting': accounting})
    )
    return binding_for(metadata, witnesses, count)


def binding_for(metadata, witnesses, count):
    result = {'records': str(count)}
    for stem, path in (('metadata', metadata), ('witnesses', witnesses)):
        data = Path(path).read_bytes()
        result[f'{stem}_sha256'] = hashlib.sha256(data).hexdigest()
        result[f'{stem}_bytes'] = len(data)
    return result


@dataclass(frozen=True)
class WordState:
    word: tuple = ()
    c: int = 0
    R: int = 0
    W: int = 0
    p3: int = 1

    def extend(self, valuation):
        c = self.c + valuation
        n = len(self.word) + 1
        return WordState(
            self.word + (valuation,),
            c,
            3 * self.R + 2**self.c,
            3 * self.W + 2**c - 2**n,
            3 * self.p3,
        )


def members(a, m, lo, hi):
    period = 2**m
    first = lo + 1 + (a - lo - 1) % period
    if first > hi:
        return 0, first, first
    last = hi - (hi - a) % period
    return 1 + (last - first) // period, first, last


def certificate(state, first, last, constants):
    n = len(state.word)
    if not 1 <= n <= 3000:
        return None
    if n < constants.K and (state.p3 * first + state.R) // 2**state.c < first:
        return 'dip'
    # The fixture constructor compares rational budget bounds. The consumer
    # separately evaluates its strict integer W_n inequality at the endpoint.
    if n <= constants.K - 172:
        lower = Fraction(state.W, 3 * state.p3) + Fraction(
            (2 ** (state.c - n) - 1) * 2 ** (n + 1) * (2**100 - 1),
            3 * state.p3 * 2**100,
        )
        upper = Fraction(last * 2**220 - constants.T220, constants.T220)
        if lower > upper:
            return 'budget'
    return None


def object_for(a, m, lo, hi, state, kind):
    obj = {
        'a': str(a),
        'm': m,
        'word': list(state.word),
        'lower_exclusive': str(lo),
        'upper_inclusive': str(hi),
        'occupancy': '0',
    }
    if kind == 'residual':
        obj['alpha'] = None
    return obj


def point_object(x, kind, constants):
    state, y = WordState(), x
    for _ in range(3000):
        numerator, valuation = 3 * y + 1, 0
        while numerator % 2 == 0:
            numerator //= 2
            valuation += 1
        state, y = state.extend(valuation), numerator
        if (kind == 'dip' and y < x) or (
            kind == 'budget' and certificate(state, x, x, constants) == 'budget'
        ):
            return object_for(
                x, max(x.bit_length(), state.c + 1), x - 1, x, state, kind
            )
    raise ValueError(f'self-made {kind} control has no point witness within cap')


def certified_partial(partial, points, constants):
    result = copy.deepcopy(partial)
    for kind, x in zip(('budget', 'dip'), points):
        leaf = next(
            obj
            for obj in result['residual']
            if int(obj['lower_exclusive']) < x <= int(obj['upper_inclusive'])
            and x % 2 ** obj['m'] == int(obj['a'])
        )
        result['residual'].remove(leaf)
        for lo, hi in (
            (int(leaf['lower_exclusive']), x - 1),
            (x, int(leaf['upper_inclusive'])),
        ):
            if members(int(leaf['a']), leaf['m'], lo, hi)[0]:
                piece = dict(leaf, lower_exclusive=str(lo), upper_inclusive=str(hi))
                result['residual'].append(piece)
        result[kind].append(point_object(x, kind, constants))
    return build_fixtures.finish(result)


def refine(constants, binding, classes, maximum_nodes):
    manifest = build_fixtures.partial(55, constants)
    manifest['format'] = check.FORMAT_V2
    manifest['input_binding'] = binding
    manifest['residual'] = []
    pending = [
        (2**z - 1, z + 1, lo, hi, WordState())
        for z, lo, hi, size in reversed(classes)
        if size
    ]
    work = Counter()
    while pending:
        a, m, lo, hi, state = pending.pop()
        size, first, last = members(a, m, lo, hi)
        if size == 0:
            continue
        work['occupied_nodes'] += 1
        # Each pending entry is a nonempty disjoint support. Retaining it
        # as residual preserves coverage when the pilot or size limit binds.
        if work['occupied_nodes'] > maximum_nodes or (
            sum(len(manifest[k]) for k in check.ORBIT_KINDS) + len(pending) + 2
            >= 1_000_000
        ):
            manifest['residual'].append(object_for(a, m, lo, hi, state, 'residual'))
            work['unrefined_supports'] += 1
            continue
        if size == 1:
            # Resetting at the actual singleton avoids bit-by-bit refinement
            # through an arbitrarily long terminal valuation.
            state, y = WordState(), first
            kind = None
            for _ in range(3000):
                numerator, valuation = 3 * y + 1, 0
                while numerator % 2 == 0:
                    numerator //= 2
                    valuation += 1
                state = state.extend(valuation)
                y = numerator
                work['singleton_orbit_blocks'] += 1
                kind = certificate(state, first, first, constants)
                if kind is not None:
                    break
            kind = kind or 'residual'
            m = max((constants.F + 2**55).bit_length(), state.c + 1)
            manifest[kind].append(object_for(first, m, lo, hi, state, kind))
            continue
        while True:
            kind = certificate(state, first, last, constants)
            if kind is not None:
                manifest[kind].append(object_for(a, m, lo, hi, state, kind))
                break
            if len(state.word) == 3000:
                manifest['residual'].append(object_for(a, m, lo, hi, state, 'residual'))
                break
            y = (state.p3 * a + state.R) // 2**state.c
            numerator, valuation = 3 * y + 1, 0
            while numerator % 2 == 0:
                numerator //= 2
                valuation += 1
            if state.c + valuation + 1 > m:
                pending.append((a + 2**m, m + 1, lo, hi, state))
                pending.append((a, m + 1, lo, hi, state))
                work['binary_splits'] += 1
                break
            state = state.extend(valuation)
            work['forced_prefix_extensions'] += 1
    build_fixtures.finish(manifest)
    return manifest, dict(work)


def build_controls(destination, constants, maximum_nodes, reuse_input=False):
    """Write one complete input pair and three exhaustive symbolic controls."""
    started = time.monotonic()
    classes, rows, streams, count = own_geometry(constants)
    destination.mkdir(parents=True, exist_ok=True)
    if reuse_input:
        binding = binding_for(
            destination / 'case_2e55.json', destination / 'case_2e55.tsv.gz', count
        )
    else:
        binding = write_input(destination, constants, rows, streams, count)
    partial = build_fixtures.partial(55, constants)
    partial['format'], partial['input_binding'] = check.FORMAT_V2, binding
    (destination / 'valid_partial_2e55.json').write_bytes(encode(partial))
    points = list(islice(chain.from_iterable(streams), 2))
    controlled = certified_partial(partial, points, constants)
    (destination / 'valid_certified_partial_2e55.json').write_bytes(encode(controlled))
    refined, work = refine(constants, binding, classes, maximum_nodes)
    data = encode(refined)
    if len(data) > 128 * 1024 * 1024:
        # The full-input partial fixture remains valid and available. An
        # oversized refined object is never filed as an accepted manifest.
        raise ValueError(
            'refined fixture exceeds 128 MiB; retain partial and lower node bound'
        )
    (destination / 'valid_refined_2e55.json').write_bytes(data)
    return {
        'candidates': count,
        'input_binding': binding,
        'refined_totals': refined['totals'],
        'work': work,
        'refined_objects': {kind: len(refined[kind]) for kind in check.KINDS},
        'refined_bytes': len(data),
        'elapsed_seconds': time.monotonic() - started,
    }


def compare_controls(retained, constants):
    """Reconstruct all six retained files, including the bounded pilot.

    Temporary construction is not a consumer acceptance. Byte equality binds
    the rerunnable construction to the separate production replays, without
    rewriting a retained witness on either success or failure.
    """
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='h55_regenerate_', dir=output) as directory:
        destination = Path(directory)
        report = build_controls(destination, constants, 2_000_000)
        classes, _, _, _ = own_geometry(constants)
        pilot, _ = refine(constants, report['input_binding'], classes, 10_000)
        (destination / 'valid_pilot_2e55.json').write_bytes(encode(pilot))
        files = {}
        for path in sorted(destination.iterdir()):
            reconstructed = path.read_bytes()
            original = retained / path.name
            files[path.name] = {
                'equal': original.is_file() and original.read_bytes() == reconstructed,
                'bytes': len(reconstructed),
                'sha256': hashlib.sha256(reconstructed).hexdigest(),
            }
        equal = all(record['equal'] for record in files.values())
        print(
            json.dumps(
                {'byte_exact': equal, 'files': files, 'construction': report},
                sort_keys=True,
            )
        )
        return 0 if equal else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE / 'assets/h55')
    parser.add_argument('--maximum-nodes', type=int, default=2_000_000)
    parser.add_argument(
        '--reuse-input',
        action='store_true',
        help='keep the existing self-made input pair; do not regenerate it',
    )
    parser.add_argument(
        '--check',
        action='store_true',
        help='reconstruct and compare all six retained controls without rewriting them',
    )
    args = parser.parse_args()
    if args.maximum_nodes < 0:
        parser.error('--maximum-nodes must be nonnegative')
    if args.check and (args.reuse_input or args.maximum_nodes != 2_000_000):
        parser.error('--check uses fresh input and the fixed retained node bounds')
    constants = check.derive_constants()
    if args.check:
        return compare_controls(args.outdir, constants)
    report = build_controls(
        args.outdir, constants, args.maximum_nodes, args.reuse_input
    )
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())

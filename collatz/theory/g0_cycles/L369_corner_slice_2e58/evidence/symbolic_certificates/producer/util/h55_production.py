"""Production orchestration and exact h55 measurements, separate from discovery."""

import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import time

from .arithmetic import ADAPTER, load_context, require
from .h55_construct import compact, construct_h55
from .h55_input import MANIFEST_BYTE_LIMIT, OBJECT_LIMIT, preflight
from .validate import ValidationFailure, validate


def source_identity(root):
    producer = Path(__file__).resolve().parents[1]
    paths = list(producer.rglob('*.py'))
    paths += [root / ADAPTER, (root / ADAPTER).parents[2] / 'util/corner_kernel.py']
    return {str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sorted(paths)}


def timed(function, *args, **kwargs):
    wall, cpu = time.monotonic_ns(), time.process_time_ns()
    result = function(*args, **kwargs)
    return result, {'wall': time.monotonic_ns() - wall, 'cpu': time.process_time_ns() - cpu}


def write_atomic(path, data):
    """Publish only fully written bytes; interrupted temporary output is incomplete."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix='.h55_', suffix='.tmp', dir=path.parent)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def measurements(manifest, statistics, acceptance, data, sources, costs):
    by_kind = {}
    orbit = []
    for kind in ('dip', 'budget', 'pinch', 'residual'):
        rows = manifest[kind]
        by_kind[kind] = {
            'objects': len(rows), 'occupancy': manifest['totals'][kind],
            'empty_objects': sum(int(obj['occupancy']) == 0 for obj in rows),
            'singleton_objects': sum(int(obj['occupancy']) == 1 for obj in rows),
            'multiple_member_objects': sum(int(obj['occupancy']) > 1 for obj in rows),
        }
        if kind != 'pinch':
            orbit.extend(rows)
    binding = manifest['input_binding']
    object_count = len(orbit)
    return {
        'format': 'symbolic_prefix_producer_measurements/2', 'h': 55,
        'manifest_sha256': hashlib.sha256(data).hexdigest(), 'manifest_bytes': len(data),
        'input_binding': binding, 'source_sha256': sources,
        'author_acceptance': acceptance['accept'], 'kinds': by_kind,
        'alpha_annotated': manifest['totals']['alpha_annotated'],
        'maximum_depth': max((len(obj['word']) for obj in orbit), default=0),
        'maximum_modulus_exponent': max((obj['m'] for obj in orbit), default=0),
        'maximum_multiple_member_modulus_exponent': max((obj['m'] for obj in orbit
                                                       if int(obj['occupancy']) > 1), default=0),
        'total_prefix_letters': sum(len(obj['word']) for obj in orbit),
        'largest_orbit_occupancy': str(max((int(obj['occupancy']) for obj in orbit), default=0)),
        'candidate_records_per_orbit_object': {'numerator': binding['records'],
                                                'denominator': str(object_count)},
        'retained_input_pair_bytes': binding['metadata_bytes'] + binding['witnesses_bytes'],
        'input_replay': acceptance['input_replay'], 'construction': statistics,
        'costs_nanoseconds': costs,
        'scope': 'Author-checked finite partition and measured representation; no tier, optimality or larger-slice claim.',
    }


def run_h55(args):
    try:
        context, constant_cost = timed(load_context)
        sources = source_identity(context.root)
        case, preflight_cost = timed(preflight, args.input_meta, args.input_witnesses, context)
        protected = {Path(args.input_meta).resolve(), Path(args.input_witnesses).resolve()}
        symbolic = Path(__file__).resolve().parents[2]
        bounded = (context.root / ADAPTER).parents[1]
        for h in (50, 54):
            protected.add((symbolic / f'assets/producer_2e{h}.json').resolve())
            for suffix in ('json', 'tsv.gz'):
                protected.add((bounded / f'assets/case_2e{h}.{suffix}').resolve())
        require(args.out.resolve() not in protected, 'h55 output would overwrite an input or legacy asset')
        if args.report:
            require(args.report.resolve() not in protected | {args.out.resolve()},
                    'h55 report would overwrite an input, legacy asset or manifest')
        product, discovery_cost = timed(
            construct_h55, context, case.binding, class_limit=args.class_limit,
            depth_cap=args.max_depth,
            object_limit=OBJECT_LIMIT if args.object_limit is None else args.object_limit,
            byte_limit=MANIFEST_BYTE_LIMIT if args.manifest_byte_limit is None else args.manifest_byte_limit,
            clip=not args.no_budget_clipping,
        )
        manifest, statistics = product
        acceptance, check_cost = timed(validate, manifest, context,
                                       input_meta=args.input_meta, input_witnesses=args.input_witnesses)
        data, serialization_cost = timed(lambda: compact(manifest) + b'\n')
        require(source_identity(context.root) == sources, 'producer source changed during production/checking')
        require(len(data) == statistics['manifest_bytes'], 'serialized output differs from exact size accounting')
        report = measurements(manifest, statistics, acceptance, data, sources, {
            'fresh_constants': constant_cost, 'input_preflight': preflight_cost,
            'discovery': discovery_cost, 'author_acceptance_replay': check_cost,
            'serialization': serialization_cost,
        })
        write_atomic(args.out, data)
        if args.report:
            write_atomic(args.report, (json.dumps(report, sort_keys=True, indent=2) + '\n').encode('utf-8'))
        sys.stderr.write('Producer h55 self-check and measurements: ' + json.dumps(report, sort_keys=True) + '\n')
        print(acceptance['accept'])
        return 0
    except ValidationFailure as error:
        print(error)
        return error.exit_code
    except (OSError, UnicodeError, ValueError) as error:
        print(f'INCOMPLETE {error}', file=sys.stderr)
        return 3

"""Construct one exact finite-prefix partition, then run the producer self-check.

Discovery uses PINCH classes and binary 2-adic refinement; h55 additionally
clips supports at exact BUDGET cutoffs and refines known singletons directly.
H55 binds the supplied input bytes before discovery and replays their records
only during validation. V1 first opens its fixed inputs during validation.
All decisions use Python integers. The default limits are 3000 odd blocks
and 2^22 examined nonempty classes; exhaustion emits forced residual leaves.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import signal
import sys

from util.arithmetic import (
    CAP, CLASS_LIMIT, EXPECTED, budget_passes, depth_violations, dip_passes,
    first_member, forced_prefix, last_member, load_context, occupancy,
    orbit_object, require, sort_objects, update_totals, valuation,
)


def forced_certificate(a, m, lower, upper, context, depth_cap):
    data = forced_prefix(a, m, depth_cap)
    x_min = first_member(a, m, lower)
    x_max = last_member(a, m, upper)
    cumulative, R, power3 = 0, 0, 1
    for depth, letter in enumerate(data.word, 1):
        R = 3 * R + (1 << cumulative)
        cumulative += letter
        power3 *= 3
        if (not depth_violations('dip', depth, context.K)
                and dip_passes(x_min, cumulative, R, power3)):
            return 'dip', data.word[:depth], data
    depth = len(data.word)
    if (not depth_violations('budget', depth, context.K)
            and budget_passes(x_max, depth, data.c, data.W, data.power3, context.T220)):
        return 'budget', data.word, data
    return None, (), data


def singleton_certificate(x, context, depth_cap):
    """Search an isolated member; the caller still refines to force the word."""
    y, cumulative, R, W, power3 = x, 0, 0, 0, 1
    word = []
    for depth in range(1, depth_cap + 1):
        numerator = 3 * y + 1
        letter = valuation(numerator)
        R = 3 * R + (1 << cumulative)
        cumulative += letter
        W = 3 * W + (1 << cumulative) - (1 << depth)
        power3 *= 3
        y = numerator >> letter
        word.append(letter)
        if (not depth_violations('dip', depth, context.K)
                and dip_passes(x, cumulative, R, power3)):
            return 'dip', tuple(word), cumulative + 1
        if (not depth_violations('budget', depth, context.K)
                and budget_passes(x, depth, cumulative, W, power3, context.T220)):
            return 'budget', tuple(word), cumulative + 1
    return None, (), 0


def construct(context, h, *, class_limit=CLASS_LIMIT, depth_cap=CAP):
    require(type(class_limit) is int and 0 <= class_limit <= CLASS_LIMIT,
            f'class limit must be an integer from 0 through {CLASS_LIMIT}')
    require(type(depth_cap) is int and 1 <= depth_cap <= CAP,
            f'depth cap must be an integer from 1 through {CAP}')
    upper = context.upper(h)
    manifest = {
        'format': 'symbolic_prefix_certificates/1',
        'slice': {'h': h, 'lower_exclusive': str(context.F),
                  'upper_inclusive': str(upper), 'odd_integers': str(1 << (h - 1))},
        'constants': context.wire(), 'dip': [], 'budget': [], 'pinch': [],
        'residual': [], 'totals': {}, 'conclusion': {},
    }
    statistics = {'class_limit': class_limit, 'depth_cap': depth_cap,
                  'examined_nonempty_classes': 0, 'binary_splits': 0,
                  'discarded_empty_children': 0, 'singleton_searches': 0,
                  'singleton_modulus_floors': 0, 'cap_reached': False}
    roots = []
    z = 1
    while (1 << z) - 1 <= upper:
        a, m = (1 << z) - 1, z + 1
        cutoff = context.cutoff(z)
        pinched = occupancy(a, m, context.F, min(upper, cutoff - 1))
        manifest['pinch'].append({'z': z, 'cutoff': str(cutoff),
                                  'occupancy': str(pinched)})
        lower = max(context.F, cutoff - 1)
        if occupancy(a, m, lower, upper):
            roots.append((a, m, lower))
        z += 1
    stack = list(reversed(roots))

    def residual(a, m, lower):
        data = forced_prefix(a, m, depth_cap)
        manifest['residual'].append(orbit_object(a, m, data.word, lower, upper, 'residual'))

    while stack:
        a, m, lower = stack.pop()
        count = occupancy(a, m, lower, upper)
        require(count > 0, 'only nonempty classes may enter the work stack')
        if statistics['examined_nonempty_classes'] == class_limit:
            statistics['cap_reached'] = True
            residual(a, m, lower)
            for pending_a, pending_m, pending_lower in stack:
                residual(pending_a, pending_m, pending_lower)
            stack.clear()
            break
        statistics['examined_nonempty_classes'] += 1

        if count == 1:
            x = first_member(a, m, lower)
            statistics['singleton_searches'] += 1
            kind, word, needed_m = singleton_certificate(x, context, depth_cap)
            if kind is None:
                residual(a, m, lower)
                continue
            # Never coarsen a singleton back over a previously separated sibling.
            if needed_m < m:
                statistics['singleton_modulus_floors'] += 1
            needed_m = max(needed_m, m)
            while m < needed_m:
                if statistics['examined_nonempty_classes'] == class_limit:
                    statistics['cap_reached'] = True
                    break
                children = (a, a + (1 << m))
                m += 1
                counts = tuple(occupancy(child, m, lower, upper) for child in children)
                require(sum(counts) == 1 and counts.count(0) == 1,
                        'singleton refinement did not partition its one member')
                a = children[counts.index(1)]
                statistics['binary_splits'] += 1
                statistics['discarded_empty_children'] += 1
                statistics['examined_nonempty_classes'] += 1
            if m < needed_m:
                residual(a, m, lower)
            else:
                require(a == x % (1 << m), 'refined residue does not contain the singleton')
                manifest[kind].append(orbit_object(a, m, word, lower, upper, kind))
            continue

        kind, word, data = forced_certificate(a, m, lower, upper, context, depth_cap)
        if kind is not None:
            manifest[kind].append(orbit_object(a, m, word, lower, upper, kind))
        elif len(data.word) == depth_cap:
            residual(a, m, lower)
        else:
            children = [(a, m + 1, lower), (a + (1 << m), m + 1, lower)]
            counts = [occupancy(child, child_m, lower, upper)
                      for child, child_m, _ in children]
            require(sum(counts) == count, 'binary refinement did not preserve occupancy')
            statistics['binary_splits'] += 1
            statistics['discarded_empty_children'] += counts.count(0)
            stack.extend(child for child, child_count in reversed(list(zip(children, counts)))
                         if child_count)

    sort_objects(manifest)
    update_totals(manifest)
    object_count = sum(len(manifest[kind]) for kind in ('dip', 'budget', 'residual'))
    statistics['objects'] = {kind: len(manifest[kind])
                             for kind in ('dip', 'budget', 'pinch', 'residual')}
    statistics['candidates_per_orbit_object'] = str(Fraction(EXPECTED[h], object_count))
    statistics['max_depth'] = max((len(obj['word']) for kind in ('dip', 'budget', 'residual')
                                   for obj in manifest[kind]), default=0)
    statistics['max_m'] = max((obj['m'] for kind in ('dip', 'budget', 'residual')
                               for obj in manifest[kind]), default=0)
    statistics['max_non_singleton_m'] = max((obj['m'] for kind in ('dip', 'budget', 'residual')
                                             for obj in manifest[kind]
                                             if int(obj['occupancy']) > 1), default=0)
    return manifest, statistics


def encoded(manifest):
    return (json.dumps(manifest, ensure_ascii=True, separators=(',', ':')) + '\n').encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--h', type=int, choices=(50, 54, 55), required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--class-limit', type=int, default=CLASS_LIMIT)
    parser.add_argument('--max-depth', type=int, default=CAP)
    parser.add_argument('--report', type=Path,
                        help='optional diagnostics file, outside the fixed manifest schema')
    parser.add_argument('--input-meta', type=Path, help='required complete h55 input metadata (v2 only)')
    parser.add_argument('--input-witnesses', type=Path, help='required complete h55 gzip input (v2 only)')
    parser.add_argument('--object-limit', type=int, help='h55 retained orbit-object cap, at most 1000000')
    parser.add_argument('--manifest-byte-limit', type=int, help='h55 exact output cap, at most 134217728')
    parser.add_argument('--no-budget-clipping', action='store_true', help='h55 binary-only fallback')
    args = parser.parse_args()
    if args.h == 55:
        if args.input_meta is None or args.input_witnesses is None:
            parser.error('--h 55 requires --input-meta and --input-witnesses')
    elif (args.input_meta is not None or args.input_witnesses is not None
          or args.object_limit is not None or args.manifest_byte_limit is not None
          or args.no_budget_clipping):
        parser.error('input bindings and h55 tuning options require --h 55')
    # A timeout is incomplete execution, never a partial certificate by itself.
    signal.alarm(1100)
    if args.h == 55:
        from util.h55_production import run_h55
        return run_h55(args)
    from util.validate import ValidationFailure, validate
    try:
        context = load_context()
        manifest, statistics = construct(context, args.h, class_limit=args.class_limit,
                                         depth_cap=args.max_depth)
        report = validate(manifest, context)
        data = encoded(manifest)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_bytes(data)
        statistics.update({'h': args.h, 'manifest_bytes': len(data),
                           'totals': manifest['totals'], 'retained_membership': report['retained']})
        diagnostics = json.dumps(statistics, sort_keys=True) + '\n'
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(diagnostics)
        sys.stderr.write('Producer self-check and compression: ' + diagnostics)
        print(report['accept'])
        return 0
    except ValidationFailure as error:
        print(error)
        return error.exit_code
    except (OSError, ValueError) as error:
        print(f'INCOMPLETE {error}', file=sys.stderr)
        return 3


if __name__ == '__main__':
    sys.exit(main())

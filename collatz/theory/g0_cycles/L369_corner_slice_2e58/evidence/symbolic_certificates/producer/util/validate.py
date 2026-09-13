"""Author-side replay of the nine contract stages, not the independent checker.

The independent consumer is developed separately. This module makes the
producer's own uniformity, format, coverage, and fault-control obligations
executable without inspecting that consumer's code or worktree.
"""

from dataclasses import dataclass
import gzip
import json
import re

from .arithmetic import (
    ADAPTER, CAP, EXPECTED, PINCHED, budget_passes, depth_violations,
    dip_passes, first_member, last_member, load_context, object_key,
    occupancy, recompute, valuation,
)


DECIMAL = re.compile(r'0|[1-9][0-9]*')
ORBIT_KEYS = {'a', 'm', 'word', 'lower_exclusive', 'upper_inclusive', 'occupancy'}
KINDS = ('dip', 'budget', 'residual')


class ValidationFailure(ValueError):
    def __init__(self, stage, label, reason):
        self.stage = stage
        self.label = label
        self.reason = reason
        self.exit_code = 2 if stage == 1 else 1
        super().__init__(f'REJECT {stage} {label} {reason}')


def check(condition, stage, label, reason):
    if not condition:
        raise ValidationFailure(stage, label, reason)


def keys(value, expected, label):
    check(type(value) is dict, 1, label, 'expected a JSON object')
    check(set(value) == set(expected), 1, label, 'incorrect key set')


def decimal(value, label):
    check(type(value) is str and DECIMAL.fullmatch(value) is not None,
          1, label, 'expected a canonical nonnegative decimal string')


def count(value, label, minimum=0):
    check(type(value) is int and value >= minimum,
          1, label, f'expected a JSON integer >= {minimum}; booleans are not integers')


def load_manifest(path):
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            check(key not in result, 1, 'manifest', f'duplicate JSON key {key}')
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValidationFailure(1, 'manifest', f'non-JSON numeric constant {value}')

    try:
        return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_pairs,
                          parse_constant=invalid_constant)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
        if isinstance(error, ValidationFailure):
            raise
        raise ValidationFailure(1, 'manifest', str(error)) from error


def schema(manifest):
    check(type(manifest) is dict, 1, 'manifest', 'expected a JSON object')
    version2 = manifest.get('format') == 'symbolic_prefix_certificates/2'
    keys(manifest, {'format', 'slice', 'constants', 'dip', 'budget', 'pinch',
                    'residual', 'totals', 'conclusion'}
         | ({'input_binding'} if version2 else set()), 'manifest')
    check(manifest['format'] in ('symbolic_prefix_certificates/1', 'symbolic_prefix_certificates/2'),
          1, 'format', 'wrong format')
    if version2:
        binding = manifest['input_binding']
        keys(binding, {'metadata_sha256', 'witnesses_sha256', 'metadata_bytes',
                       'witnesses_bytes', 'records'}, 'input_binding')
        for key in ('metadata_sha256', 'witnesses_sha256'):
            check(type(binding[key]) is str and re.fullmatch(r'[0-9a-f]{64}', binding[key]) is not None,
                  1, 'input_binding.' + key, 'expected lowercase SHA-256')
        for key in ('metadata_bytes', 'witnesses_bytes'):
            count(binding[key], 'input_binding.' + key)
        decimal(binding['records'], 'input_binding.records')
    cell = manifest['slice']
    keys(cell, {'h', 'lower_exclusive', 'upper_inclusive', 'odd_integers'}, 'slice')
    count(cell['h'], 'slice.h')
    for key in ('lower_exclusive', 'upper_inclusive', 'odd_integers'):
        decimal(cell[key], 'slice.' + key)
    constants = manifest['constants']
    keys(constants, {'K', 'A', 'F', 'T220', 'L400', 'derivation_sha256'}, 'constants')
    for key in ('K', 'A', 'F', 'T220', 'L400'):
        decimal(constants[key], 'constants.' + key)
    check(type(constants['derivation_sha256']) is str
          and re.fullmatch(r'[0-9a-f]{64}', constants['derivation_sha256']) is not None,
          1, 'constants.derivation_sha256', 'expected lowercase SHA-256')
    full_tuples = set()
    lower, upper = int(cell['lower_exclusive']), int(cell['upper_inclusive'])
    for kind in KINDS:
        objects = manifest[kind]
        check(type(objects) is list, 1, kind, 'expected a JSON array')
        for index, obj in enumerate(objects):
            label = f'{kind}[{index}]'
            keys(obj, ORBIT_KEYS | ({'alpha'} if kind == 'residual' else set()), label)
            for key in ('a', 'lower_exclusive', 'upper_inclusive', 'occupancy'):
                decimal(obj[key], label + '.' + key)
            count(obj['m'], label + '.m', 1)
            a, m = int(obj['a']), obj['m']
            check(0 < a < (1 << m) and a % 2 == 1, 1, label, 'noncanonical odd residue')
            left, right = int(obj['lower_exclusive']), int(obj['upper_inclusive'])
            check(lower <= left < right <= upper, 1, label, 'clipped interval outside stated slice')
            check(type(obj['word']) is list, 1, label + '.word', 'expected a JSON array')
            for letter in obj['word']:
                count(letter, label + '.word', 1)
            # Depth bounds are semantic check 4, including the depth-3001 control.
            key = object_key(obj)
            check(key not in full_tuples, 1, label, 'repeated full support tuple')
            full_tuples.add(key)
            if kind == 'residual' and obj['alpha'] is not None:
                alpha = obj['alpha']
                keys(alpha, {'nu', 'bands'}, label + '.alpha')
                count(alpha['nu'], label + '.alpha.nu')
                check(type(alpha['bands']) is list, 1, label + '.alpha.bands', 'expected array')
                for band in alpha['bands']:
                    keys(band, {'r', 'occupancy'}, label + '.alpha.band')
                    count(band['r'], label + '.alpha.r')
                    decimal(band['occupancy'], label + '.alpha.occupancy')
                check(alpha['bands'] == sorted(alpha['bands'], key=lambda band: band['r']),
                      1, label + '.alpha.bands', 'bands are not sorted')
        check(objects == sorted(objects, key=object_key), 1, kind, 'objects are not sorted')
    check(type(manifest['pinch']) is list, 1, 'pinch', 'expected a JSON array')
    for index, obj in enumerate(manifest['pinch']):
        label = f'pinch[{index}]'
        keys(obj, {'z', 'cutoff', 'occupancy'}, label)
        count(obj['z'], label + '.z', 1)
        decimal(obj['cutoff'], label + '.cutoff')
        decimal(obj['occupancy'], label + '.occupancy')
    check(manifest['pinch'] == sorted(manifest['pinch'], key=lambda obj: obj['z']),
          1, 'pinch', 'classes are not sorted')
    keys(manifest['totals'], {'dip', 'budget', 'pinch', 'residual', 'alpha_annotated'}, 'totals')
    for key, value in manifest['totals'].items():
        decimal(value, 'totals.' + key)
    keys(manifest['conclusion'], {'residual_occupancy', 'unconditional_exclusion'}, 'conclusion')
    decimal(manifest['conclusion']['residual_occupancy'], 'conclusion.residual_occupancy')
    check(type(manifest['conclusion']['unconditional_exclusion']) is bool,
          1, 'conclusion.unconditional_exclusion', 'expected a JSON boolean')
    if version2:
        from .h55_input import OBJECT_LIMIT
        check(sum(len(manifest[kind]) for kind in KINDS) <= OBJECT_LIMIT,
              1, 'manifest', 'h55 orbit object limit exceeded')


@dataclass(frozen=True, slots=True)
class Support:
    a: int
    m: int
    lower: int
    upper: int
    label: str

    def occupancy(self):
        return occupancy(self.a, self.m, self.lower, self.upper)

    def first(self):
        return first_member(self.a, self.m, self.lower)

    def last(self):
        return last_member(self.a, self.m, self.upper)


def orbit_support(obj, label):
    return Support(int(obj['a']), obj['m'], int(obj['lower_exclusive']),
                   int(obj['upper_inclusive']), label)


def pinch_support(obj, context, upper, label):
    z = obj['z']
    return Support((1 << z) - 1, z + 1, context.F,
                   min(upper, int(obj['cutoff']) - 1), label)


def validate_depth(kind, depth, K, label, cap=CAP):
    violations = depth_violations(kind, depth, K, cap)
    check(not violations, 4, label, 'depth violates: ' + '; '.join(violations))


def validate_dip_endpoint(support, data):
    """Primitive-callable endpoint validator; no production constants bypass."""
    check(support.occupancy() > 0, 4, support.label, 'empty DIP support')
    check(dip_passes(support.first(), data.c, data.R, data.power3),
          4, support.label, 'DIP fails at smallest member with affine offset R_n')


def validate_alpha(obj, support, data, context):
    annotation = obj['alpha']
    if annotation is None:
        return
    crossings = [(j, letter - 1) for j, letter in enumerate(data.word, 1) if letter > 1]
    nu = annotation['nu']
    check(1 <= nu <= len(crossings), 4, support.label, 'ALPHA nu exceeds forced crossings')
    crossings = crossings[:nu]
    last_j = crossings[-1][0]
    expected_bands = []
    for r in range(1, 201):
        lower, upper = max(support.lower, context.edges[r + 1]), min(support.upper, context.edges[r])
        size = occupancy(support.a, support.m, lower, upper)
        if size == 0:
            continue
        expected_bands.append({'r': r, 'occupancy': str(size)})
        first = first_member(support.a, support.m, lower)
        period = 1 << (r + 1)
        check((first + 1) % period == 0 and (size == 1 or support.m >= r + 1),
              4, support.label, f'ALPHA first-order membership fails in band {r}')
        check(crossings[0][0] - r >= 1, 4, support.label, f'ALPHA E_1 < 1 in band {r}')
        check(6 * last_j + 150 <= context.K - r, 4, support.label, f'ALPHA guard fails in band {r}')
        D, numerator = 0, 0
        for j, delta in crossings:
            numerator += (1 << D) * ((1 << delta) - 1) * (1 << (j - r)) * 3**(last_j - j)
            D += delta
        check(numerator > 3**(last_j - r), 4, support.label, f'ALPHA strict inequality fails in band {r}')
    check(annotation['bands'] == expected_bands, 4, support.label,
          'ALPHA bands differ: duplicate, missing, extra, or wrong occupancy')
    check(sum(int(band['occupancy']) for band in expected_bands) == support.occupancy(),
          4, support.label, 'ALPHA leaves uncovered members')


def supports_overlap(left, right):
    """Exactly the clipped-support rule, including compatible but disjoint pieces."""
    coarse, fine = sorted((left, right), key=lambda support: support.m)
    if fine.a % (1 << coarse.m) != coarse.a:
        return False
    return occupancy(fine.a, fine.m, max(left.lower, right.lower),
                     min(left.upper, right.upper)) > 0


def validate_disjoint(supports):
    """Visit every compatible pair once; incompatible pairs are disjoint by residue.

    Sorting by modulus means each compatible earlier support is an ancestor
    residue, including equality. Exact interval counting remains necessary for
    PINCH/kept pairs and repeated residues with different clipped intervals.
    """
    by_m = {}
    masks = {}
    for support in sorted(supports, key=lambda s: (s.m, s.a, s.lower, s.upper)):
        if support.occupancy() == 0:
            continue
        for m, residues in by_m.items():
            for other in residues.get(support.a & masks[m], ()):
                check(not supports_overlap(other, support), 6, support.label,
                      f'clipped support overlaps {other.label}')
        if support.m not in by_m:
            by_m[support.m] = {}
            masks[support.m] = (1 << support.m) - 1
        by_m[support.m].setdefault(support.a, []).append(support)


def retained_membership(manifest, context, orbit_rows, h):
    """The only consumption of per-integer witnesses: complete support membership."""
    expected = EXPECTED[h]
    check(sum(support.occupancy() for _, _, support, _ in orbit_rows) == expected,
          9, 'retained', 'orbit occupancy differs from retained candidate count')
    members = {}
    for kind, _, support, _ in orbit_rows:
        period = 1 << support.m
        for x in range(support.first(), support.upper + 1, period):
            check(x not in members, 9, support.label, 'candidate has multiple orbit supports')
            members[x] = kind
    check(len(members) == expected, 9, 'retained', 'wrong unique orbit population')
    root = (context.root / ADAPTER).parents[1] / 'assets'
    try:
        metadata = load_manifest(root / f'case_2e{h}.json')
    except ValidationFailure as error:
        raise ValidationFailure(9, 'retained', error.reason) from error
    inputs = metadata.get('input', {})
    check(inputs.get('constants') == context.reference and inputs.get('height_log2') == h
          and inputs.get('expected_candidates') == expected,
          9, 'retained', 'retained input metadata differs from fresh derivation')
    cutoffs = {obj['z']: int(obj['cutoff']) for obj in manifest['pinch']}
    matrix = {kind: {result: 0 for result in KINDS} for kind in ('D', 'B')}
    previous, seen = 0, 0
    try:
        with gzip.open(root / f'case_2e{h}.tsv.gz', 'rt', encoding='ascii', newline='') as stream:
            header = stream.readline()
            check(header == f'L369_CERT_V1\t{h}\t3000\t{context.F}\t{context.T220}\n',
                  9, 'retained', 'wrong retained header')
            for line in stream:
                check(line.endswith('\n'), 9, 'retained', 'unterminated record')
                fields = line[:-1].split('\t')
                check(len(fields) == 3 and DECIMAL.fullmatch(fields[0]) is not None
                      and fields[1] in ('D', 'B') and DECIMAL.fullmatch(fields[2]) is not None,
                      9, 'retained', 'malformed record')
                offset, old_kind, depth = int(fields[0]), fields[1], int(fields[2])
                x = context.F + offset
                check(previous < offset <= 1 << h and x % 2 == 1 and 1 <= depth <= CAP,
                      9, 'retained', 'unordered, out-of-slice, or invalid record')
                check(x in members, 9, 'retained', f'candidate offset {offset} lacks an orbit support')
                z = valuation(x + 1)
                check(x >= cutoffs[z], 9, 'retained', f'candidate offset {offset} is PINCH-excluded')
                matrix[old_kind][members.pop(x)] += 1
                previous = offset
                seen += 1
    except (OSError, EOFError, UnicodeError) as error:
        raise ValidationFailure(9, 'retained', str(error)) from error
    check(seen == expected and not members, 9, 'retained', 'streams do not end together')
    check(int(manifest['totals']['pinch']) == PINCHED[h], 9, 'pinch', 'wrong retained pinch complement')
    return matrix


def retained_membership_v2(manifest, context, orbit_rows, input_meta, input_witnesses):
    """Validate the actual h55 pair and consume its complete support membership."""
    from .h55_input import exact_equal, preflight, verify_stream

    check(input_meta is not None and input_witnesses is not None, 9, 'input_binding',
          'v2 requires caller-supplied metadata and witness paths')
    try:
        case = preflight(input_meta, input_witnesses, context)
        check(exact_equal(manifest['input_binding'], case.binding), 9, 'input_binding',
              'actual metadata/witness bytes or complete record count differ')
        expected = case.domain.candidates
        check(sum(support.occupancy() for _, _, support, _ in orbit_rows) == expected,
              9, 'retained', 'orbit occupancy differs from complete h55 candidate count')
        check(int(manifest['totals']['pinch']) == case.domain.pinched, 9, 'pinch',
              'PINCH occupancy differs from exact h55 complement')
        members = {}
        for kind, _, support, _ in orbit_rows:
            for x in range(support.first(), support.upper + 1, 1 << support.m):
                check(x not in members, 9, support.label, 'candidate has multiple orbit supports')
                members[x] = kind
        check(len(members) == expected, 9, 'retained', 'wrong unique h55 orbit population')
        report = verify_stream(case, context, members)
        return report
    except (OSError, UnicodeError, ValueError) as error:
        if isinstance(error, ValidationFailure):
            raise
        raise ValidationFailure(9, 'retained', str(error)) from error


def validate(manifest, context=None, *, input_meta=None, input_witnesses=None):
    """Run all nine stages in order. This author check confers no independent standing."""
    schema(manifest)  # 1
    if context is None:
        try:
            context = load_context()
        except (OSError, UnicodeError, ValueError) as error:
            raise ValidationFailure(2, 'constants', str(error)) from error
    h = manifest['slice']['h']
    version2 = manifest['format'] == 'symbolic_prefix_certificates/2'
    if version2:
        check(h == 55, 2, 'slice', 'v2 requires exactly h = 55')
        upper = context.F + (1 << 55)
    else:
        check(h in EXPECTED, 2, 'slice', 'only h = 50 and h = 54 are supported')
        upper = context.upper(h)
    check(manifest['constants'] == context.wire(), 2, 'constants', 'fresh derivation differs')
    check(manifest['slice'] == {'h': h, 'lower_exclusive': str(context.F),
                                'upper_inclusive': str(upper), 'odd_integers': str(1 << (h - 1))},
          2, 'slice', 'slice differs from fixed domain')
    orbit_rows = []
    for kind in KINDS:  # 3: finish forcing for every object before any certificate test.
        for index, obj in enumerate(manifest[kind]):
            support = orbit_support(obj, f'{kind}[{index}]')
            data = recompute(support.a, len(obj['word']))
            check(support.m >= data.c + 1, 3, support.label, 'm < c_n + 1')
            check(data.word == tuple(obj['word']), 3, support.label, 'stated word differs from residue orbit')
            orbit_rows.append((kind, obj, support, data))
    for kind, obj, support, data in orbit_rows:  # 4
        depth = len(data.word)
        validate_depth(kind, depth, context.K, support.label)
        check(support.occupancy() > 0, 4, support.label, 'empty orbit support')
        if kind == 'residual':
            if version2:
                check(obj['alpha'] is None, 4, support.label, 'h55 forbids nonnull ALPHA annotations')
            else:
                validate_alpha(obj, support, data, context)
            continue
        endpoint = support.first() if kind == 'dip' else support.last()
        endpoint_data = recompute(endpoint, depth)
        check(endpoint_data.word == data.word, 4, support.label, 'endpoint word disagrees with forced word')
        if kind == 'dip':
            validate_dip_endpoint(support, data)
            check(endpoint_data.y < endpoint, 4, support.label, 'actual endpoint orbit does not dip')
        else:
            check((1 << 100) * (1 << 171) < 3**171, 4, support.label, 'BUDGET tail guard fails')
            check(budget_passes(endpoint, depth, endpoint_data.c, endpoint_data.W,
                                endpoint_data.power3, context.T220),
                  4, support.label, 'BUDGET fails at largest member with debt W_n')
    pinched_rows = [(obj, pinch_support(obj, context, upper, f'pinch[{i}]'))
                    for i, obj in enumerate(manifest['pinch'])]
    for _, obj, support, _ in orbit_rows:  # 5
        check(int(obj['occupancy']) == support.occupancy(), 5, support.label, 'occupancy differs')
    for obj, support in pinched_rows:
        check(int(obj['occupancy']) == support.occupancy(), 5, support.label, 'occupancy differs')
    validate_disjoint([support for _, _, support, _ in orbit_rows]
                      + [support for _, support in pinched_rows])  # 6
    totals = {kind: str(sum(int(obj['occupancy']) for obj in manifest[kind]))
              for kind in ('dip', 'budget', 'pinch', 'residual')}
    check(sum(int(value) for value in totals.values()) == 1 << (h - 1),
          7, 'partition', 'occupancies do not sum to the odd slice')
    totals['alpha_annotated'] = str(sum(support.occupancy() for kind, obj, support, _ in orbit_rows
                                         if kind == 'residual' and obj['alpha'] is not None))
    check(manifest['totals'] == totals, 7, 'totals', 'totals differ')
    check(manifest['conclusion'] == {'residual_occupancy': totals['residual'],
                                    'unconditional_exclusion': totals['residual'] == '0'},
          7, 'conclusion', 'conclusion differs from residual occupancy')
    zmax = (upper + 1).bit_length() - 1
    check([obj['z'] for obj in manifest['pinch']] == list(range(1, zmax + 1)),
          8, 'pinch', 'required z classes missing, duplicated, or extra')
    for obj, support in pinched_rows:  # 8
        z, cutoff = obj['z'], int(obj['cutoff'])
        check(cutoff == context.cutoff(z), 8, support.label, 'cutoff differs from exact ceiling')
        first = first_member(support.a, support.m, max(context.F, cutoff - 1))
        check(context.keep(z, first), 8, support.label, 'first kept member fails keep inequality')
        if first <= upper:
            previous = first - (1 << support.m)
            if context.F < previous <= upper:
                check(not context.keep(z, previous), 8, support.label,
                      'preceding in-slice member also passes keep inequality')
    if version2:
        input_report = retained_membership_v2(manifest, context, orbit_rows,
                                               input_meta, input_witnesses)  # 9
        retained = input_report['membership']
    else:
        retained = retained_membership(manifest, context, orbit_rows, h)  # 9
    residual = int(totals['residual'])
    result = {'accept': 'ACCEPT COMPLETE' if residual == 0 else f'ACCEPT PARTIAL residual={residual}',
              'retained': retained}
    if version2:
        result['input_replay'] = input_report
    return result

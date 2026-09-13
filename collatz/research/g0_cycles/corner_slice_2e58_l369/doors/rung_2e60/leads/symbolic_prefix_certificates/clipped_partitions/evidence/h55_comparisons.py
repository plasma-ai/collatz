"""Check the frozen h55 alternative and capped family against the actual inputs.

The complete alternative shares the already checked incompatible basis with
the original producer family. Only its wire format and input binding were
added to the frozen mathematical family. This module verifies that reversible
transformation and runs both complete production consumers, without discovery.
"""
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from construct import check_upper, require

SOURCE_SHA256 = 'fb607f1b3fd2f06624511f99a5d4b519b56f130ee36c2f8c70649f39a99517ab'
BASIS_SHA256 = 'db5d8bec425a5f2791ccd240bd76e16b4c1d2c8f1cd6c1a5f4af6b6ebc62078b'
CAPPED_SHA256 = '5e2151d305d4da216df8014fcd36ceda0264daa7e0e15024321d6a314c071734'
ORIGINAL_SHA256 = 'd7c102be0f656ef59a690442ed6c048e46fca0c9a345b1a645505563b36b8433'
CHECKER_DRIVER = '''import json,sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import check
r=check.check_bytes(Path(sys.argv[2]).read_bytes(),input_meta=Path(sys.argv[3]),input_witnesses=Path(sys.argv[4]))
print(json.dumps({'accept':r.line,'totals':r.totals,'metrics':r.metrics,'retained':r.retained},sort_keys=True))
'''
PRODUCER_DRIVER = '''import json,sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from util.validate import load_manifest,validate
r=validate(load_manifest(Path(sys.argv[2])),input_meta=Path(sys.argv[3]),input_witnesses=Path(sys.argv[4]))
print(json.dumps(r,sort_keys=True))
'''


def digest(data):
    return hashlib.sha256(data).hexdigest()


def compact(value):
    return (json.dumps(value, separators=(',', ':'), ensure_ascii=True) + '\n').encode('ascii')


def metrics(manifest):
    objects = manifest['dip'] + manifest['budget'] + manifest['residual']
    return {
        'objects': {kind: len(manifest[kind]) for kind in ('dip', 'budget', 'pinch', 'residual')},
        'orbit_objects': len(objects),
        'singleton_objects': sum(int(obj['occupancy']) == 1 for obj in objects),
        'multiple_member_objects': sum(int(obj['occupancy']) > 1 for obj in objects),
        'maximum_prefix_depth': max((len(obj['word']) for obj in objects), default=0),
        'maximum_modulus_exponent': max((obj['m'] for obj in objects), default=0),
        'total_letters': sum(len(obj['word']) for obj in objects),
    }


def actual_consumers(root, symbolic, path, inputs, expected):
    outputs = {}
    for engine, driver in (('checker', CHECKER_DRIVER), ('producer', PRODUCER_DRIVER)):
        command = [sys.executable, '-c', driver, str(symbolic / engine), str(path),
                   str(inputs / 'case_2e55.json'), str(inputs / 'case_2e55.tsv.gz')]
        result = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=900)
        require(result.returncode == 0, f'{engine} failed: ' + result.stdout + result.stderr)
        report = json.loads(result.stdout)
        require(report['accept'] == expected, f'{engine} outcome differs')
        outputs[engine] = report
        print(f'PASS h55 {path.stem} actual {engine}: ' + json.dumps(report, sort_keys=True), flush=True)
    observed = outputs['checker']['retained']['input']
    require(observed['complete_stream'] and observed['candidate_count'] == 3841302,
            'complete actual h55 traversal missing')
    require(observed['replayed_orbit_blocks'] == 134989325 and observed['maximum_witness_depth'] == 177,
            'actual h55 witness replay accounting differs')
    require(observed['witness_kinds'] == {'DIP': 15, 'BUDGET': 3841287, 'S': 0},
            'actual retained witness kinds differ')
    require(outputs['producer']['input_replay']['witness_odd_steps'] == observed['replayed_orbit_blocks'],
            'consumer witness traversal counts differ')
    return outputs


def check_retained_h55(root, assets, c, original, lower):
    symbolic = root / 'collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates'
    inputs = symbolic.parent / 'bounded_scanner/h55_inputs/assets'
    original_path = symbolic / 'assets/producer_2e55.json'
    require(digest(original_path.read_bytes()) == ORIGINAL_SHA256, 'original producer bytes changed')
    record = json.loads((assets / 'clipped_2e55.binding.json').read_bytes())
    stored = (assets / 'clipped_2e55.json.gz').read_bytes()
    data = gzip.decompress(stored)
    require(record['bound_file'] == {
        'path': 'clipped_2e55.json.gz', 'compressed_sha256': digest(stored),
        'compressed_bytes': len(stored), 'decoded_sha256': digest(data), 'decoded_bytes': len(data)},
        'compressed or decoded upper custody differs')
    bound = json.loads(data)
    require(compact(bound) == data, 'bound serialization differs')
    mathematical = {k: v for k, v in bound.items() if k not in ('format', 'input_binding')}
    require(digest(compact(mathematical)) == record['mathematical_fields_sha256'], 'mathematical fields differ')
    restored = dict(bound)
    restored.pop('input_binding')
    restored['format'] = 'clipped_prefix_partition/unbound'
    source = compact(restored)
    require(len(source) == 30070534 and digest(source) == SOURCE_SHA256,
            'binding changed the original mathematical family')
    require(record['source_unbound'] == {'sha256': SOURCE_SHA256, 'bytes': len(source),
            'format': 'clipped_prefix_partition/unbound'}, 'source binding record differs')
    require(bound['format'] == 'symbolic_prefix_certificates/2', 'unbound wire format retained')
    expected_binding = {'metadata_sha256': digest((inputs / 'case_2e55.json').read_bytes()),
                        'witnesses_sha256': digest((inputs / 'case_2e55.tsv.gz').read_bytes()),
                        'metadata_bytes': (inputs / 'case_2e55.json').stat().st_size,
                        'witnesses_bytes': (inputs / 'case_2e55.tsv.gz').stat().st_size,
                        'records': '3841302'}
    require(bound['input_binding'] == record['input_binding'] == expected_binding == original['input_binding'],
            'actual H pair binding differs')
    basis = (assets / 'clipped_2e55.basis.json.gz').read_bytes()
    require(digest(basis) == BASIS_SHA256, 'shared h55 lower basis changed')
    require(record['shared_basis'] == {'path': 'clipped_2e55.basis.json.gz', 'sha256': BASIS_SHA256,
            'compressed_bytes': len(basis), 'decoded_bytes': len(gzip.decompress(basis))},
            'shared basis storage differs')
    upper = check_upper(c, bound)
    require(upper['objects'] == lower['object_lower_bound'] == 122317 and
            upper['letters'] == lower['letter_lower_bound'] == 6045462,
            'bound alternative does not attain the shared lower bounds')
    original_metrics, bound_metrics = metrics(original), metrics(bound)
    require(original_metrics['singleton_objects'] == 103896 and bound_metrics['singleton_objects'] == 102337,
            'singleton comparison differs')
    require(bound_metrics['maximum_prefix_depth'] == 177 and bound_metrics['maximum_modulus_exponent'] == 261,
            'alternative depth or forcing maximum differs')
    capped_path = assets / 'capped_2e55.json'
    capped_data = capped_path.read_bytes()
    require(digest(capped_data) == CAPPED_SHA256 and len(capped_data) == 18346, 'capped original bytes changed')
    capped = json.loads(capped_data)
    require(capped['input_binding'] == expected_binding, 'capped input pair differs')
    require(capped['totals'] == {'dip': '6', 'budget': '872071', 'pinch': '18014398505640682',
            'residual': '2969225', 'alpha_annotated': '0'}, 'capped partition totals differ')
    require(capped['conclusion'] == {'residual_occupancy': '2969225', 'unconditional_exclusion': False},
            'capped residual was promoted to exclusion')
    with tempfile.TemporaryDirectory(prefix='clipped_h55_consumers_') as directory:
        bound_path = Path(directory) / 'clipped_2e55.json'
        bound_path.write_bytes(data)
        complete = actual_consumers(root, symbolic, bound_path, inputs, 'ACCEPT COMPLETE')
        partial = actual_consumers(root, symbolic, capped_path, inputs, 'ACCEPT PARTIAL residual=2969225')
    require({k: complete['checker']['metrics'][k] for k in bound_metrics} == bound_metrics,
            'bound consumer metrics differ from retained family')
    capped_metrics = metrics(capped)
    require({k: partial['checker']['metrics'][k] for k in capped_metrics} == capped_metrics,
            'capped consumer metrics differ from retained family')
    require(partial['checker']['retained']['by_support_kind']['residual'] == 2969225,
            'retained pointwise input witnesses were incorrectly credited as symbolic exclusions')
    print('PASS h55 frozen comparison: ' + json.dumps({
        'original': original_metrics | {'decoded_bytes': original_path.stat().st_size},
        'alternative': bound_metrics | record['bound_file'],
        'shared_basis': record['shared_basis'],
        'capped': capped_metrics | {'decoded_bytes': len(capped_data), 'residual': 2969225},
    }, sort_keys=True), flush=True)

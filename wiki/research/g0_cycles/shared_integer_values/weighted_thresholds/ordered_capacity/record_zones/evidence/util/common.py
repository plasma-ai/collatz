"""Shared paths and the existing exact ordered-cylinder implementation."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

EVIDENCE = Path(__file__).resolve().parents[1]
ORDERED = EVIDENCE.parents[1]
THRESHOLDS = ORDERED.parent

def load(name, path):
    spec = spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ValueError('local evidence module')
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

m = load('record_zone_ordered_model', ORDERED/'evidence/util/model.py')

def need(ok, label):
    if not ok:
        raise ValueError(label)

def core_words(big=False, bridges=False):
    records = json.loads((THRESHOLDS/'evidence/assets/closure_words.json').read_text())
    words = [(key, records[key]['word']) for key in ('coarse37','patch306','bridge1277')]
    packing = json.loads((ORDERED/'evidence/assets/packing_words.json').read_text())
    words += [(f'pack{i}',list(map(int,row['word']))) for i,row in enumerate(packing)]
    words += [('two306',[1]*127+[2]*179)]
    if big:
        words += [('two15601',[1]*6475+[2]*9126)]
    if bridges:
        records = json.loads((ORDERED/'evidence/assets/bridge_words.json').read_text())
        need(len(records)==75,'seventy-five retained bridges')
        words += [(f'bridge_{i}',list(map(int,row['word']))) for i,row in enumerate(records)]
    return words

CONTROLS = [(1,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),
            (19,3,5),(23,3,5),(187,3,5),(347,3,5),(217,3,59)]

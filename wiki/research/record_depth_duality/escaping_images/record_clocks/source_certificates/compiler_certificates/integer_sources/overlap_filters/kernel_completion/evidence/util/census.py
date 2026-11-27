"""Replay the commissioned finite census; diagnose its affordability range."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import importlib.util, sys, json, time
from util.pricing import scan
from util.helpers import need
HERE = Path(__file__).resolve().parent
OWNER = HERE.parents[3]
spec = importlib.util.spec_from_file_location('census_util', OWNER / 'evidence/util/__init__.py', submodule_search_locations=[str(OWNER / 'evidence/util')])
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)
from census_util.phases import census

def run():
    start = time.monotonic()
    cs = census(60, minimum_depth=23)
    need(len(cs['rows']) == 2600, 'exact finite obligation')
    need([dict(g=r['g'], word=r['word'], length=r['length']) for r in cs['rows']] == json.loads((HERE.parent / 'assets/no000_sources.json').read_text()), 'complete unchanged source census')
    summary = Counter()
    samples = []
    best = None
    root_cases = []
    for idx, row in enumerate(cs['rows']):
        w = list(map(int, row['word']))
        g = row['g']
        for A in (2, 3):
            for m in range(6, min(60, len(w) // (A + 1)) + 1):
                out = scan('no000', w, g, m, A * m)
                summary[A, m, 'count'] += 1
                summary[A, m, 'full'] += int(out['exact_all_shift_rank'] == out['N'])
                summary[A, m, 'cap_positive'] += int(out['affordable_cap'] > 0)
                summary[A, m, 'root'] += int(out['all_entrances_zero'])
                if best is None or out['affordable_cap'] > best['affordable_cap']:
                    best = out
                if out['all_entrances_zero']:
                    root_cases.append(out)
                if g == 984228754703373248:
                    samples.append(out)
        if idx % 500 == 0:
            pass
    result = dict(count=2600, longest=max((x['length'] for x in cs['rows'])), leading_zero=sum((x['word'][0] == '0' for x in cs['rows'])), summary=[dict(A=k[0], m=k[1], kind=k[2], value=v) for k, v in sorted(summary.items())], best_cap=best, longest_samples=samples, whole_kernel_roots=root_cases)
    need(result == json.loads((HERE.parent / 'assets/census_pricing.json').read_text()), 'exact affordability census')
    pass
    return result

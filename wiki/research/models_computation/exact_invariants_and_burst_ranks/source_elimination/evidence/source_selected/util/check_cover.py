"""Recompute the complete finite cylinder tests and their stated scope."""
import json
from cover import ROOT, need, run

for even, odd, expected in [
    (12, 40, (1820, 0, 0, '0')),
    (20, 60, (588464, 83699, 47316, '531046/4782969')),
]:
    run(even, odd, 800000)
    result = json.loads((ROOT / f'cover_e{even}_o{odd}.json').read_text())
    need(not result['capped'] and result['remaining_states'] == 0,
         'complete finite search with no omitted pending branch')
    need(max(map(int, result['depth_counts'])) < odd, 'odd cap never binds')
    actual = tuple(result[k] for k in ('states', 'raw_payments', 'cover_count', 'mass'))
    need(actual == expected, 'stated complete finite census')
print('PASS: both bounded covers rebuilt; no universal coverage assertion')

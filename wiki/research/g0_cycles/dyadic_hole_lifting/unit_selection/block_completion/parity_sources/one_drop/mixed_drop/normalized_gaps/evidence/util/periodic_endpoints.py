"""Stress the endpoint classification with periodic words at both ends."""
from support import require, OUTPUT
from collections import Counter
from pathlib import Path
import json
from closing_polynomial import run as wrap_run
from literal_sources import word, states
from synchronization import make_data, check_one

def run():
    out = []
    for case in range(4):
        data = make_data(200 + case)
        for endpoint in [0] if case == 0 else [0, 72]:
            for b in range(endpoint, endpoint + 4):
                data['types'][b] = int(case < 2)
                data['permutations'][b] = 0 if case == 2 else 3
        data['closing'] = 28 + 2 * sum(data['types'])
        rr = wrap_run(data, 16)
        w = word(data['types'], data['permutations'], 2, data['closing'])
        xs, _, _, _ = states(w)
        checks = [check_one(e, w, xs) for e in rr['all_endpoint_residuals']]
        counts = dict(Counter((c['status'] for c in checks)))
        record = {'case': case, 'data': data, 'stats': counts, 'residuals': rr['all_endpoint_residuals'], 'checks': checks}
        out.append(record)
        print(case, counts, flush=True)
    (OUTPUT / 'periodic_endpoints.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    run()

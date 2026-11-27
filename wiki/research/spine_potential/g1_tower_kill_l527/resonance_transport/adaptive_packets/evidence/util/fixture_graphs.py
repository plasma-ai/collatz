"""Same-orbit, full-support tests on the original normalization fixtures."""

from __future__ import annotations

from .validation import OUTPUT, require

import json
from pathlib import Path

from .enumeration import three_corrections,suffix_states
from .ordered_paths import certify_same_orbit,least_loss_path

HERE = OUTPUT


def main():
    source=json.loads((HERE/'support_search.json').read_text())
    out=[]
    for row in source['fixtures']:
        if row['name'] in ('ladder','perturbed'):
            continue
        triple=three_corrections(row['C'],row['a'],row['K'],row['D'],row['N'])
        suffix=suffix_states(row,triple)
        certify_same_orbit(suffix)
        loss=least_loss_path(suffix['states'])
        out.append(dict(name=row['name'],three=triple,suffix=suffix,least_loss=loss))
        print('full support graph',row['name'],loss['status'],loss.get('exact_debt_factor'),flush=True)
    (HERE/'fixture_graphs.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()

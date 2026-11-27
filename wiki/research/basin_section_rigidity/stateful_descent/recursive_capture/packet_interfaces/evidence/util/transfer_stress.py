"""Fixed-original test beyond the first unmatched ternary digit.
The displayed transfer cap is a restricted positive search, not completeness.
"""

from pathlib import Path
import json, sys, time
from balanced_transfers import catalogue, tail_search
from early_trits import original_mod
from adaptive_trits import replay

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def run(s, amax=10):
    h = 696308463521251329
    cat = catalogue(amax)
    if not not cat['unresolved']:
        raise ValueError("Exact arithmetic obligation failed: not cat['unresolved']")
    nres = original_mod(h, s)
    out = []
    start = time.monotonic()
    for row in cat['rows']:
        ans = tail_search(nres, row['a'], row['y'], s, cap=500000)
        item = dict(transfer=row, answer=ans)
        out.append(item)
        if ans['status'] == 'paid':
            t = row['tmin']
            item['certificate'] = replay(h, 2 * t, 2 * t + s, row['H'] + ans['word'])
            print(json.dumps(dict(s=s, transfer=row, answer=ans)), flush=True)
            break
    result = dict(
        h=h,
        s=s,
        amax=amax,
        original_residue=nres,
        queries=out,
        seconds=time.monotonic() - start,
    )
    (HERE / f'transfer_stress_{s}_{amax}.json').write_text(json.dumps(result, indent=2))
    print(
        json.dumps(
            dict(
                s=s,
                amax=amax,
                queries=len(out),
                paid=sum((x['answer']['status'] == 'paid' for x in out)),
                cap=sum((x['answer']['status'] == 'cap' for x in out)),
                visits=sum((x['answer']['visits'] for x in out)),
                seconds=result['seconds'],
            )
        ),
        flush=True,
    )
    return result


if __name__ == '__main__':
    for s in [int(x) for x in sys.argv[1:]] or [40, 44, 48]:
        run(s)

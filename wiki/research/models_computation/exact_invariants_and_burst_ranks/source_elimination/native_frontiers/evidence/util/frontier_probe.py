"""Complete finite inverse layers; no asymptotic conclusion from a nonhit."""
import json
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def descendants(z, depth):
    layer = {z: ''}
    best = (z, '')
    rows = []
    for d in range(depth + 1):
        here = min(layer)
        if here < best[0]:
            best = here, layer[here]
        rows.append({'depth': d, 'count': len(layer),
                     'minimum': here, 'minimum_word': layer[here],
                     'best_so_far': best[0], 'best_word': best[1]})
        nxt = {}
        for q, word in layer.items():
            nxt.setdefault(2*q, word+'E')
            if q % 3 == 2:
                nxt.setdefault((2*q-1)//3, word+'O')
        layer = nxt
    return rows


def replay(z, word):
    for c in word:
        if c == 'E':
            z *= 2
        else:
            need(z % 3 == 2, 'native inverse O')
            z = (2*z-1)//3
    return z


def layer_at(z, depth):
    layer = {z: ''}
    for _ in range(depth):
        nxt = {}
        for q, word in layer.items():
            nxt.setdefault(2*q, word+'E')
            if q % 3 == 2:
                nxt.setdefault((2*q-1)//3, word+'O')
        layer = nxt
    return layer


def minimum_from(frontier, depth):
    layer = dict(frontier)
    best = min((q, word) for q, word in layer.items())
    for _ in range(depth):
        nxt = {}
        for q, word in layer.items():
            nxt.setdefault(2*q, word+'E')
            if q % 3 == 2:
                nxt.setdefault((2*q-1)//3, word+'O')
        layer = nxt
        best = min(best, min((q, word) for q, word in layer.items()))
    return best


def prune(frontier, digits, width):
    buckets = {}
    for q in sorted(frontier):
        bucket = buckets.setdefault(q % (3**digits), [])
        if len(bucket) < width:
            bucket.append(q)
    return {q:frontier[q] for bucket in buckets.values() for q in bucket}


def main():
    z, x, y = 59273317, 79031089, 5057989717
    need(replay(z, 'EO') == x, 'fixture x')
    need(replay(z, 'EEEEEEEO') == y, 'fixture y')
    rows = {'x': descendants(x, 35), 'y': descendants(y, 35)}
    need(replay(y, 'EO'+'O'*15) == 15400959, 'rank reversal tail')
    report = {'fixture': {'z':z, 'x':x, 'y':y}, 'rows':rows,
              'first_strict_reversal': next((d for d in range(36)
                  if rows['y'][d]['best_so_far'] < rows['x'][d]['best_so_far']), None)}
    (OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'}))
    for d in [10,16,17,20,25,30,35]:
        print(json.dumps({'depth':d, 'x':rows['x'][d], 'y':rows['y'][d]}))
    complete = layer_at(z, 8)
    cover_rows=[]
    for digits in [1,2,3,4]:
        for width in [1,2,3]:
            kept=prune(complete,digits,width)
            cover_rows.append({'digits':digits,'width':width,
                               'full_size':len(complete),'kept':len(kept),
                               'minimum':minimum_from(kept,17)})
    report['frontier8']={'complete':minimum_from(complete,17),'pruned':cover_rows,
                         'full_frontier':sorted(complete.items())}
    (OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report['frontier8']))


if __name__ == '__main__':
    main()

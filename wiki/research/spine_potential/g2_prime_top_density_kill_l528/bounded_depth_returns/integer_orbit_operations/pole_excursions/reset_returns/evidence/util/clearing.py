"""Compare a sufficient height certificate with actual full-depth exits."""
import json
from .arithmetic import OUT, need, full_trace
from .envelopes import v2
def main():
    rows = []
    for name in ('paid_expanding', 'even_clearing', 'nested_32', 'nested_64', 'nested_128', 'nested_256'):
        d = json.loads((OUT / (name + '.json')).read_text())
        ys, yo, yd = full_trace(int(d['companion']))
        first = next((i for i in range(996, len(ys)) if yd[i] <= 12))
        first0 = next((i for i in range(996, len(ys)) if yd[i] == 0))
        cert = []
        for i in range(996, len(ys)):
            k = v2(ys[i])
            if not k:
                continue
            u = ys[i] >> k
            if (u + 1) ** 3 <= 2 ** (2 * k):
                need(yd[i] == 0, 'clearing: yd[i] == 0')
                cert.append(dict(time=i, k=k, u=str(u), D=yd[i]))
                break
        need(cert, 'clearing: cert')
        rows.append(dict(name=name, first_D12=first, first_D0=first0, first_height_certificate=cert[0], output_steps=len(ys) - 1))
    need([r['first_height_certificate']['time'] for r in rows] == [6370, 5982, 7293, 8166, 9607, 12581], "clearing: [r['first_height_certificate']['time'] for r in rows] == [6370, 5982, 7293, 8166, 9607, 12581]")
    (OUT / 'clearing.json').write_text(json.dumps(rows, indent=2))
    print(json.dumps(rows, indent=1))

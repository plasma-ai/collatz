"""Exact normalized metric comparisons for block contacts."""

from checks import require
import json
from math import log2
from free_images import OUT
from transport import metric, chart, ratio

data = {}
for name in ("tm_0_1", "tm_0_2", "tm_0_3", "folded_2_2", "folded_3_3", "folded_4_4"):
    d = json.loads((OUT / f"{name}.json").read_text())
    T, _ = metric(d)
    G, cert = chart(T, d)
    data[name] = G
results = []
for a, b in [
    ("tm_0_2", "folded_2_2"),
    ("tm_0_3", "folded_3_3"),
    ("folded_2_2", "folded_3_3"),
    ("folded_3_3", "folded_4_4"),
]:
    C, i = ratio(data[a], data[b])
    lg = log2(int(C.p)) - log2(int(C.q))
    results.append(
        dict(first=a, second=b, dilation=str(C), log2_dilation=lg, maximizing_row=i)
    )
    print(a, b, "log2 C", round(lg, 3), flush=True)
(OUT / "folded_transport.json").write_text(json.dumps(results))

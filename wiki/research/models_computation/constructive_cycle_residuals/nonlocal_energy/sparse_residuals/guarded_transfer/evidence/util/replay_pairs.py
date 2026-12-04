"""Independent integer-only PS exclusion by exact gap clusters and tail buckets."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import itertools
import json
import os
import sys
import time
from collections import defaultdict
from pathlib import Path

from replay_integer import build

w = json.loads(Path(sys.argv[1]).read_text())
out = Path(sys.argv[2])
print('pid', os.getpid(), flush=True)
D, ns, labels = build(w)
started = time.monotonic()
a, b = 40, 24
U = (1 << (a-1)) * 3 ** (b-1)
threshold = U * D
clusters = []
start = 0
for j in range(1, len(ns)):
    if ns[j] - ns[j-1] >= threshold:
        clusters.append(range(start, j))
        start = j
clusters.append(range(start, len(ns)))
count = zeros = 0
def check(i,j):
    global count, zeros
    N = abs(ns[j]-ns[i])
    count += 1
    if not N:
        zeros += 1
        return
    N //= N & -N
    while N % 3 == 0:
        N //= 3
    require((N >= D), (labels[i], labels[j]))

for cluster in clusters:
    for i,j in itertools.combinations(cluster, 2):
        check(i,j)
for M in (1 << a, 3 ** b):
    buckets = defaultdict(list)
    for i,N in enumerate(ns):
        buckets[N % M].append(i)
    for ix in buckets.values():
        for i,j in itertools.combinations(ix,2):
            check(i,j)
r = dict(PS=False, complete=True, integer_only=True, coordinates=len(ns),
         pairs=len(ns)*(len(ns)-1)//2, checked_with_multiplicity=count,
         zeros=zeros, clusters=len(clusters), max_cluster=max(map(len,clusters)),
         a=a,b=b,seconds=time.monotonic()-started)
out.write_text(json.dumps(r,indent=2))
print(json.dumps(r),flush=True)

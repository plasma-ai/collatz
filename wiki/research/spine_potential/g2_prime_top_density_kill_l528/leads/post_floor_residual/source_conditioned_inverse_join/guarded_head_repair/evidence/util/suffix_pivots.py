"""All-length lower-source tests for every integral suffix of W."""
from fractions import Fraction as F
import json
import subprocess
from util.repair_checks import coeff, need, orbit, head_cuts
from util.repair_checks import W


def main(executable):
    n = 26712363
    x = int(orbit(n, 4)[0][-1]); A = F(27, 16)
    M,P,C = coeff(W)
    q = F(2**M*x-C, 3**P)
    states, counts, _ = orbit(q, M)
    targets = sorted({int(z) for z in states if z.denominator == 1})
    run = subprocess.run([str(executable),str(n),*map(str,targets)],capture_output=True,text=True,check=True)
    data = json.loads(run.stdout)
    need(data['checked_sources'] == n-1 and data['upper'] == n, 'complete finite source range')
    for hit in data['hits']:
        ns, os, v = orbit(hit['n'], hit['t'])
        need(ns[-1] == hit['target'] and os[-1] == hit['o'], 'literal hit replay')
        need(all(z >= hit['n'] for z in ns), 'pre-descent hit')
        hit['word'] = v
    rows = []
    for h,z in enumerate(states):
        if z.denominator != 1:
            continue
        tail = W[h:]; mt,pt,ct = coeff(tail)
        threshold = A / F(3**pt, 2**mt)
        cap = (z/threshold).__ceil__()-1
        need(threshold > 1 and cap <= n, 'all-length finite-source reduction applies')
        hits = [r for r in data['hits'] if r['target'] == z]
        gains = [r for r in hits if F(3**r['o'],2**r['t']) > threshold]
        best = max(hits,key=lambda r:F(3**r['o'],2**r['t']),default=None)
        row = dict(h=h,state=int(z),suffix=tail,threshold=str(threshold),cap=cap,
                   hits=len(hits),gain_hits=len(gains),best=best)
        if gains:
            chosen = max(gains,key=lambda r:F(3**r['o'],2**r['t']))
            head = chosen['word'] + tail
            certificate = head_cuts(n,'1101',head)
            need(certificate['deficit'] == 0 and F(certificate['gamma']) > 1,
                 'new changed-word gain with full original conductor')
            row['repair'] = dict(word=head,**certificate)
        rows.append(row)
    return dict(original=n,endpoint=x,source_range=n,source_run={k:v for k,v in data.items() if k!='hits'},
                rows=rows)

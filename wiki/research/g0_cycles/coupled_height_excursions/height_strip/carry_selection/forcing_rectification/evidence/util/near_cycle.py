"""Independent integer replay of every near-cycle hit and small local witnesses."""

import json
import os
import shutil
import subprocess
from pathlib import Path

from util.sum_cycle_control import need
from util.seam_residue import unit_pair,path
from util.gap_shadow import prefix_shadow

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def check_near_cycles():
    compiler=shutil.which(os.environ.get('CXX','c++'))
    need(compiler is not None, 'C++ compiler is required for the declared finite domain')
    binary=HERE/'near_cycle'
    subprocess.run([compiler,'-O3','-std=c++17',str(ASSETS/'near_cycle.cpp'),'-o',str(binary)],
                   check=True)
    run=subprocess.run([str(binary),'1000001','8'],check=True,capture_output=True,text=True)
    need('TOTAL tests=16102150 hits=13 reversals=0' in run.stdout,
         'complete stated bounded near-cycle domain')
    (HERE/'near_cycle.log').write_text(run.stdout)
    rows=[]
    for line in (HERE/'near_cycle.log').read_text().splitlines():
        if not line.startswith('HIT '):continue
        r={k:int(v) for k,v in (item.split('=') for item in line.split()[1:])}
        s=unit_pair(r['t'],r['x'],r['y'])
        need(s['a']==r['a'] and s['H']==r['H'],'both exact exponent totals')
        need(s['delta']==r['delta'] and s['k']==r['k'],'signed defects independently replayed')
        need(s['x'][-1]==r['xt'] and s['y'][-1]==r['yt'],'ordinary finite endpoints')
        need(s['reverses']==bool(r['reversal']),'exact reversal comparison')
        need(s['delta']==(1 << (r['H']+1))*r['j'],'nonzero-kick parameter')
        rows.append(s)
    need(len(rows)==13 and sum(r['t']==5 for r in rows)==4 and sum(r['t']==17 for r in rows)==9,
         'all thirteen printed near-cycle hits')
    controls=[]
    for x,b,H in [(103,7,5),(203,11,6)]:
        p=prefix_shadow(x,b,H,1);n=p['substitution_steps']
        xx,wx=path(x,n);bb,wb=path(b,n)
        need(min(xx+bb)>1,'both conductor-direction paths avoid one')
        need(sum(wx)==p['source_total'] and sum(wb)==p['shadow_total'],'both full prefix totals')
        controls.append(dict(relation=[x,b,H],source=xx,shadow=bb,source_word=wx,shadow_word=wb))
    need(3*7+1==22 and 22%5!=0,'complement reset 7 to 5 is not an ordinary edge')
    out=dict(near_cycle_hits=rows,conductor_direction_controls=controls)
    (HERE/'near_cycle_replay.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: 13 ordinary returned-sum near-cycle hits, both direction witnesses, literal complement obstruction')

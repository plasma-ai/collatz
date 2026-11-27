"""Validate the first-descent sieve and test the complete-frontier proposal."""
import json
import subprocess
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from frontier_probe import layer_at, prune, replay, need

HERE=Path(__file__).resolve().parent


def run(bound,targets):
    result=subprocess.run([str(OUT/'avoid_frontier'),str(bound),*map(str,targets)],
                           text=True,capture_output=True,check=True)
    result=json.loads(result.stdout)
    if result['outcome']=='hit':
        x=result['first_start']
        for _ in range(result['clock']):
            x=(3*x+1)//2 if x%2 else x//2
        need(x==result['target'],'literal hit replay')
    return result


def slow(bound,targets):
    targets=set(targets)
    for q in range(1,bound):
        x=q;seen=set()
        for d in range(10000):
            if x in targets:return q,x,d
            if x in seen:break
            seen.add(x)
            x=(3*x+1)//2 if x%2 else x//2
        else:raise RuntimeError('slow calibration exhausted')
    return None


tests=[]
for bound,targets in [(16,[16]),(16,[40]),(150,[160,175]),(200,[208,242]),
                      (1000,[1024]),(1000,[1001,1003,1007]),(1000,[1025,2005,100003])]:
    result=run(bound,targets)
    reference=slow(bound,targets)
    need((result['outcome']=='hit')==(reference is not None),'independent hit status')
    if reference is not None:
        need((result['first_start'],result['target'],result['clock'])==reference,
             'independent exact first hit')
    tests.append({'bound':bound,'targets':targets,'result':result})
z=59273317
frontier=layer_at(z,8)
kept=prune(frontier,1,3)
need(len(frontier)==15 and len(kept)==9,'complete chosen frontiers')
need(all(replay(z,w)==q for q,w in frontier.items()),'native frontier replay')
report={'calibrations':tests,'source':z,'cut':8,'width_per_residue':3,'modulus':3,
        'full_frontier':sorted(frontier.items()),'retained':sorted(kept.items()),
        'result':run(z,sorted(kept))}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report),flush=True)

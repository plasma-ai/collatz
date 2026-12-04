"""Fresh exact census with guarded unsigned 128-bit arithmetic.

Requires a C compiler supporting unsigned __int128; the executable and its
output remain under the driver's ignored output directory. Count obligations
are exact; the auxiliary W sums use long double and remain diagnostic.
"""
import json
import os
from pathlib import Path
import shlex
import subprocess

from require import require

HERE=Path(__file__).resolve().parent


def replay_census(h,out,dump=None):
    require(1<=h<=40,'census height outside the guarded domain')
    out=Path(out)
    out.mkdir(parents=True,exist_ok=True)
    binary=out/'native_census'
    compiler=shlex.split(os.environ.get('CC','cc'))
    flags=[]
    if dump is not None:
        require(1<=dump<=40,'source-panel depth outside the guarded domain')
        flags=[f'-DDUMP={dump}']
    subprocess.run([*compiler,'-O3','-std=c11',*flags,str(HERE/'native_census.c'),
                    '-lm','-o',str(binary)],check=True,capture_output=True,text=True)
    result=subprocess.run([str(binary),str(h)],check=True,capture_output=True,text=True)
    row=json.loads(result.stdout)
    require(row['h']==h and row['N'][0]==1 << (h-1),'complete source-domain count')
    require(row['capped']==0,'census reached the boundary cap')
    require(all(a>=b for a,b in zip(row['N'],row['N'][1:])), 'nested survivor counts')
    observed=json.loads((HERE.parent/'assets/native_census_observations.json').read_text())
    expected=next((r for r in observed if r['h']==h),None)
    if expected is not None:
        for key in ('N','dmax','argmax','capped'):
            require(row[key]==expected[key],f'exact census mismatch: {key}')
    (out/f'native_census_{h}.json').write_text(json.dumps(row,indent=2)+'\n')
    if dump is not None:
        panel=[dict(zip(('x','first_descent'),map(int,line.split())))
               for line in result.stderr.splitlines() if line.strip()]
        require(len(panel)==row['N'][dump-1],'complete requested deep-source panel')
        if h==33 and dump==11:
            expected=json.loads((HERE.parent/'assets/deep_sources_h33.json').read_text())
            require(panel==expected,'deep-source panel mismatch')
        (out/f'deep_sources_{h}_{dump}.json').write_text(json.dumps(panel,indent=2)+'\n')
    return row


def replay_mergers(h,out):
    require(1<=h<=40,'merger census height outside the guarded domain')
    out=Path(out)
    out.mkdir(parents=True,exist_ok=True)
    binary=out/'merger_census'
    compiler=shlex.split(os.environ.get('CC','cc'))
    subprocess.run([*compiler,'-O3','-std=c11',str(HERE/'merger_census.c'),
                    '-o',str(binary)],check=True,capture_output=True,text=True)
    result=subprocess.run([str(binary),str(h)],check=True,capture_output=True,text=True)
    row=json.loads(result.stdout)
    require(row['h']==h and row['N'][0]==1 << (h-1),'complete merger source domain')
    require(all(m<=n for m,n in zip(row['M'],row['N'])),'merger survivor subset')
    observed=json.loads((HERE.parent/'assets/merger_census_observations.json').read_text())
    expected=next((r for r in observed if r['h']==h),None)
    if expected is not None:
        require(row==expected,'exact merger census mismatch')
    (out/f'merger_census_{h}.json').write_text(json.dumps(row,indent=2)+'\n')
    return row

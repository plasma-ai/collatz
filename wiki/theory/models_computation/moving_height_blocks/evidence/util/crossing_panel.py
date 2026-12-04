"""Native tests of first power crossings and native signed controls."""
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'
import json

from .floor_windows import require, panel
from .carry_support import native_block
from .crossing_scan import inspect


def main():
    here=OUT
    previous=panel()
    rows=[]
    for item in previous:
        x,d,c=item['x'],item['d'],item['c']
        y=x
        A=T=C=0
        actual=power=None
        blocks=[]
        for j in range(1,17):
            r=native_block(y,d,c)
            C=d**r['t']*C+(r['C']<<A)
            A+=r['a']
            T+=r['t']
            y=r['z']
            require((y<<A)==d**T*x+C,'original source carried across full panel')
            if power is None and d**T<(1<<A):
                power=j
            if actual is None and y<x:
                actual=j
            blocks.append(dict(j=j,t=r['t'],a=r['a'],defect=r['a']-r['t'],
                               T=T,A=A,power_contracts=d**T<(1<<A),
                               endpoint_descends=y<x))
            if actual is not None:
                break
        ordinary=None
        if d==3 and c==1:
            ordinary=inspect(x,limit=100000)
            require(ordinary['native_descent'] and ordinary['homogeneous_cross'],
                    'displayed target source first ordinary and power crossings agree')
            require(power==actual,'displayed target boundary and power crossings agree')
        elif d==3:
            require(actual is None and power is None,'signed control survives')
        elif x in (13,17,27):
            require(actual is None and power==1,'small positive control stays at native boundary cycle')
        rows.append(dict(x_hex=hex(x),d=d,c=c,h=x.bit_length()-1,
                         first_boundary_descent=actual,
                         first_boundary_power_crossing=power,
                         ordinary_first_T=None if ordinary is None else ordinary['T'],
                         blocks=blocks))
    (OUT/'crossing_panel.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('native originals',len(rows),'positive target sources',
          sum(r['d']==3 and r['c']==1 for r in rows),flush=True)
    print('controls',[(r['d'],r['c'],int(r['x_hex'],16),
                       r['first_boundary_descent'],r['first_boundary_power_crossing'])
                      for r in rows if r['d']!=3 or r['c']!=1],flush=True)

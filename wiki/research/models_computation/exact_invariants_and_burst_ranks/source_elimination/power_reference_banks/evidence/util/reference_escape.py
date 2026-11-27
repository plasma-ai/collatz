"""Lift a positive ternary reference and test other exact power-bank cuts."""
import json,sys
from pathlib import Path
from guard_code import P,need
from common import OLD_EVIDENCE
sys.path.insert(0,str(OLD_EVIDENCE))
from util.compiler import Compiler
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)
X=2894;r=0;period=1;roots=[]
for j in range(24):
 mod=3**(j+7);ep=2*3**(j+6)
 choices=[r+d*period for d in range(3) if pow(2,(527+(P%ep)*(r+d*period))%ep,mod)==X%mod]
 need(len(choices)==1,'unique reference root lift')
 r=choices[0];period*=3;roots.append(r)
N=527+P*r
bank=Compiler(N).run(18,cap=300000)
result={'reference_X':X,'root_depth':24,'root':r,'roots':roots,'bank':bank}
(OUT/'reference_escape.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'root':r,'roots_first':roots[:8],'status':bank['status'],
                 'complete_E_layers':bank['complete_E_layers'],'visited':bank['visited'],
                 'hits':bank['hits']}),flush=True)

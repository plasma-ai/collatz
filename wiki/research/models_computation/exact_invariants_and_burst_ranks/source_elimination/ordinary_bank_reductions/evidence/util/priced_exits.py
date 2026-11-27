"""Price every nonnegative exit shift usable at a fixed excess E allowance."""
import json
from pathlib import Path
from .fixed_input import target_parameter
from .compiler import Compiler, literal
from .family import need

HERE=Path(__file__).resolve().parent.parent/"output"


def main():
    for NN in (41,527):
        complete=Compiler(NN).run(6,stop_on_payer=False)
        encoded={((1<<(NN+h['a']))+int(h['B']))//3**h['k']-1 for h in complete['hits']}
        need(encoded==literal(NN,6),'independent complete literal inverse tree')
    calibration=Compiler(527+243*(1<<3940)*16469).run(12,cap=1000000)
    need(calibration['status']=='payer','known long ternary merger is admitted by the compiler')
    t=target_parameter();N=527+243*(1<<3940)*t
    rows=[]
    for s in range(30):
        bank=Compiler(N+s,target_N=N).run(29-s,cap=1000000)
        need(bank['status']=='complete_budget' and bank['complete_E_layers']==29-s and not bank['hits'],
             'complete priced bank has no smaller original')
        bank.update(s=s,residual_E_budget=29-s)
        rows.append(bank)
        print(json.dumps({k:v for k,v in bank.items() if k!='history'}),flush=True)
        (HERE/'priced_exits.json').write_text(json.dumps({'t':str(t),'extra_E_budget':29,'rows':rows,
               'scope':'every nonnegative shift available at excess even budget29; no conclusion on larger budgets'},indent=2)+'\n')


if __name__=='__main__':main()

"""Test the nonpeaked repair against complete same-count native minima."""
from pathlib import Path
from time import monotonic
import json
from triple_spans import require
from minplus_profiles import solve

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def main():
    first=json.loads((HERE/'minplus_profiles.json').read_text())[0]['best']['target_word']
    cases=[('repaired_terminal14303',first),
           ('retained355',[1,1,1,2,3,1,2,1,2,1,2,1,1,2,3,1,2])]
    out=[]
    for name,word in cases:
        started=monotonic(); row={'name':name,**solve(word)}
        out.append(row)
        print(json.dumps({'name':name,'forcing':row['forcing'],
            'source_minimum':min(row['source']),'best_phase_zero':None if row['best'] is None else row['best']['target_phase_zero'],
            'strict':row['strict'],'states_retained':row['states_retained'],
            'seconds':monotonic()-started}),flush=True)
        if row['strict']:
            word2=row['best']['target_word']
            started=monotonic(); row2={'name':name+'_minimum',**solve(word2)}
            out.append(row2)
            print(json.dumps({'name':row2['name'],'forcing':row2['forcing'],
                'source_minimum':min(row2['source']),'strict':row2['strict'],
                'states_retained':row2['states_retained'],'seconds':monotonic()-started}),flush=True)
    (HERE/'native_minima.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()

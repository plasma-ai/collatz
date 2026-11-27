"""Rebuild exact ordinary-source inputs before every selected evidence group."""
import json
from runtime import INPUTS, OUT, params, native_word, RETURN_WORD
from core import need
paid=params(INPUTS['paid_j']);word=INPUTS['prefix']+INPUTS['tail']
need(len(word)==902 and len(INPUTS['prefix'])==767 and len(INPUTS['tail'])==135,'fixed finite word lengths')
need(word[:639]==RETURN_WORD,'common 639-letter prefix')
need(native_word(paid['A'],0,902,-10)==word,'unchanged paid source reconstructed')
need(word[768:781]=='1101010100101','retained contrary bits')
(OUT/'symbolic_source.json').write_text(json.dumps(paid)+'\n')
(OUT/'actual_late.json').write_text(json.dumps({'bits':word[639:]})+'\n')
rows=[]
for name,exit_word,length in [('ee','00',777),('eoe','010',INPUTS['window_length'])]:
    r=params(INPUTS[name+'_j']);w=native_word(r['A'],0,length,-10)
    need(w[:767]==INPUTS['prefix'] and w[767:767+len(exit_word)]==exit_word,'fixed actual exit')
    r.update(exit=exit_word,bits=w[639:])
    if name=='ee':r['hit']={'clock':777}
    rows.append(r)
for r in [paid,*rows]:
    N,A=r['N'],r['A'];m=3**24
    numerator=(pow(2,N+6,m)+17)%m
    need(numerator%3**23==0 and numerator//3**23==2,'whole K divisor and original canonical residue')
    need(N%54==0 and N%162!=0 and A+1386<=N-2,'fixed progression and price range')
(OUT/'exit_panel.json').write_text(json.dumps(rows)+'\n')
print('three exact original integers and all native input words reconstructed')

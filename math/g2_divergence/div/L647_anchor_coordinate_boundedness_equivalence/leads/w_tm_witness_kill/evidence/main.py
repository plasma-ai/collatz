#!/usr/bin/env python3
"""Run the exact W_TM composition battery and pin its paper-audit receipts.

Default is the full finite check (13 natural welds, four deep welds through
2^1024, 256 A1 identities, 512 functional-equation coefficients).  Expected
runtime under five seconds.  The external transcendence theorem is documented,
not re-proved, by assets/AUDIT.md.  Exit 0 iff every executable check passes.
"""
from pathlib import Path
import subprocess,sys,re
E=Path(__file__).resolve().parent; A=E/'assets'; O=E/'output'; O.mkdir(exist_ok=True)
audit=(A/'AUDIT.md').read_text()
markers=[
 'Bugeaud--Yao', '(p,w,r,s)=(2,7,1,243)',
 'max(128,243)=243<2^14', 'Candidate proof at Tier-0 lead standing',
 'one countable explicit word',
]
for m in markers: assert m in audit,m
receipt=(A/'PAPER.sha256').read_text().strip()
assert re.fullmatch(r'[0-9a-f]{64}  .+Bugeaud_Yao_2017\.pdf',receipt),receipt
assert receipt.startswith('e8f906e6fc16fa33e497792e3e6a42e44aff865cbb18bf7be2ffa51ba7c85143  ')
p=subprocess.run([sys.executable,str(E/'util/wtm_battery.py')],capture_output=True,text=True,timeout=120)
(O/'wtm_breadth.txt').write_text(p.stdout+p.stderr)
if p.returncode:
    print((O/'wtm_breadth.txt').read_text(),file=sys.stderr);raise SystemExit(p.returncode)
print(p.stdout.strip())
print('PASS audit scope markers and pinned PDF digest receipt')
print('ALL EVIDENCE LEGS PASS')

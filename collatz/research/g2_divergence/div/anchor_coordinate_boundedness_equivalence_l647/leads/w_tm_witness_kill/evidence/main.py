#!/usr/bin/env python3
"""Run the exact W_TM composition battery and check its paper-audit record.

Default is the full finite check (13 natural welds, four deep welds through
2^1024, 256 A1 identities, 512 functional-equation coefficients).  Expected
runtime under five seconds.  The external transcendence theorem is documented,
not re-proved, by assets/AUDIT.md.  Exit 0 iff every executable check passes.
"""
from pathlib import Path
import subprocess,sys
E=Path(__file__).resolve().parent; A=E/'assets'; O=E/'output'; O.mkdir(exist_ok=True)
audit=(A/'AUDIT.md').read_text()
markers=[
 'Bugeaud--Yao', '(p,w,r,s)=(2,7,1,243)',
 'max(128,243)=243<2^14', 'Candidate proof at Tier-0 lead standing',
 'one countable explicit word',
]
for m in markers: assert m in audit,m
shelf='collatz/library/bugeaud_yao_2017_padic_irrationality_exponents/bugeaud_yao_2017_padic_irrationality_exponents.pdf'
REPO_ROOT = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / "collatz").is_dir() and (parent / "tools").is_dir()
)
pdf=REPO_ROOT/shelf  # repository root; the library card holds the paper
assert pdf.is_file(),shelf
p=subprocess.run([sys.executable,str(E/'util/wtm_battery.py')],capture_output=True,text=True,timeout=120)
(O/'wtm_breadth.txt').write_text(p.stdout+p.stderr)
if p.returncode:
    print((O/'wtm_breadth.txt').read_text(),file=sys.stderr);raise SystemExit(p.returncode)
print(p.stdout.strip())
print('PASS audit scope markers present and shelf PDF held at the library path')
print('ALL EVIDENCE LEGS PASS')

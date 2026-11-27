"""Recompute actual-source affine and block-response evidence.

From the repository root run the command in this owner's evidence page.
All groups run by default and with --quick: exact integers/Fraction and
installed gmpy2, one thread, below2GiB, typically tens of seconds.
The all-length claims use the written affine proof and completed root
cutoff; finite two-block and clock panels imply no all-word exclusion.
"""
import json,subprocess,sys
from pathlib import Path
from tools import Checker,evidence_parser

def main():
 evidence_parser(__doc__).parse_args()
 here=Path(__file__).resolve().parent
 output=here/'output';output.mkdir(exist_ok=True)
 checker=Checker()
 for name in ['first_tests','block_responses','adjacent_minimum','two_block_repairs','paid_pair_returns','controls_and_center','embedding_test']:
  target=output/(name+'.json')
  if target.exists():target.unlink()
  proc=subprocess.run([sys.executable,'-O',str(here/'util'/(name+'.py'))],capture_output=True,text=True)
  (output/(name+'.txt')).write_text(proc.stdout+proc.stderr)
  checker.check(name,proc.returncode==0 and target.exists(),proc.stderr[-1500:] if proc.returncode else 'fresh exact obligations completed')
  if proc.returncode or not target.exists():return checker.finish()
 actual=json.loads((output/'adjacent_minimum.json').read_text())
 witness=json.loads((here/'assets/adjacent_witness.json').read_text())
 checker.check('exact adjacent witness',actual==witness,'reconstructed full source, roots, cutoff and original price')
 first=json.loads((output/'first_tests.json').read_text())
 checker.check('all actual affine pairs',first['frontier_size']==35 and first['live_size']==24 and first['ordered_pairs']==276 and first['zero_intercept_pairs']==0,'complete actual cut12')
 panel=json.loads((output/'block_responses.json').read_text())
 checker.check('one-block panel',panel['same_depth_failures']==276 and panel['repaired_by_different_depth']==257 and len(panel['still_no_one_block_response'])==19,'every receiver reached its proved cutoff')
 two=json.loads((output/'two_block_repairs.json').read_text())
 checker.check('finite two-block panel',two['visits']==55377 and two['local_pairs']==19 and two['price_comparison_repairs']==0,'complete stated waits0..128 only')
 pair=json.loads((output/'paid_pair_returns.json').read_text())
 checker.check('finite return rectangle',pair['K']==16384 and not pair['matches'],'coefficient-prescribed centered returns only')
 embed=json.loads((output/'embedding_test.json').read_text())
 checker.check('initial macro transfer',len(embed['source_checks'])==12 and not any(r['first_native'] for r in embed['source_checks']),'three conjugacies at four stated cuts only')
 return checker.finish()

if __name__=='__main__':raise SystemExit(main())

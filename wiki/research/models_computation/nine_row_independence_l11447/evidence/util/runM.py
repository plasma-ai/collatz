"""Stage M. Run from the unpacked archive with Python 3.10+."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from shutil import copyfile
import sys
scripts=['kernM','fourM','polyM','boundM','directM','auditM']
weights=[f'{p}{m}-{s}{suffix}.txt' for m in (4,12) for s in (1,3) for p,suffix in
         [('w','')]+[('r','-'+str(q)) for q in [11,13,17,19,23]]]
inputs=['means9.py','signK.py','poly.txt']+weights+[v+'.py' for v in scripts]
def replay():
    if not __debug__:raise RuntimeError('Turn assertions on')
    root=Path(__file__).resolve().parent
    out=[]
    with TemporaryDirectory() as tmp:
        for name in inputs:copyfile(root/name,Path(tmp)/name)
        for script in scripts:
            print('Running',script,flush=True)
            r=run([sys.executable,'-B',script+'.py'],cwd=tmp,text=True,stdout=-1,check=True)
            lines=r.stdout.splitlines()
            out.append('['+script+']')
            out+=lines
            print('\n'.join(lines[-1:] if script=='fourM' else lines),flush=True)
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    actual=replay()
    log=Path(__file__).with_name('replayM.log')
    if log.exists():
        assert actual.splitlines()==log.read_text().splitlines()
        print('PASS, matched replayM.log')
    else:print('PASS, reference log absent')

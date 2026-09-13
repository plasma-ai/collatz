"""Replay the unchanged repaired-L620 review package from its exact inputs.

This filing wrapper checks custody and runs the frozen keeper, its negative
controls, and the frozen author programs/controls. It does not grade the
report. Default runtime is about two minutes; each leg has a 180-second cap.
--check-custody reads bytes only. --extract requires a new output directory.
"""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tarfile
import tempfile


HERE=Path(__file__).resolve().parent
INVENTORY_SHA256='a5310fc872d5a9a35d65aeaa95a51c32455124e22d5a3feda2469049a60bedf6'


def require(condition,message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def archive_members(path):
    result={}
    with tarfile.open(path,'r:gz') as archive:
        for member in archive.getmembers():
            name=PurePosixPath(member.name)
            require(member.isfile() and not name.is_absolute() and '..' not in name.parts,'invalid archive member')
            require(str(name)==member.name and member.name not in result,'ambiguous archive member')
            require(0 <= member.size <= 1024*1024,'archive member exceeds bounded package size')
            source=archive.extractfile(member)
            require(source is not None,'missing archive contents')
            result[member.name]=source.read()
    return result


def custody():
    files=archive_members(HERE/'assets/submitted_package.tar.gz')
    require('INVENTORY.sha256' in files,'missing submitted inventory')
    inventory=files['INVENTORY.sha256']
    require(digest(inventory)==INVENTORY_SHA256,'submitted inventory differs')
    expected={}
    for line in inventory.decode().splitlines():
        value,name=line.split('  ',1)
        name=name.removeprefix('./')
        require(name not in expected and len(value)==64,'invalid inventory row')
        expected[name]=value
    require(set(files)==set(expected)|{'INVENTORY.sha256'} and len(files)==33,'submitted package is not complete')
    for name,value in expected.items():
        require(digest(files[name])==value,'changed submitted bytes: '+name)
    require((HERE/'assets/report.md').read_bytes()==files['report.md'],'loose report differs')
    require((HERE/'keepers/v3_keeper.py').read_bytes()==files['keepers/v3_keeper.py'],'loose keeper differs')
    subject=json.loads(files['subject/V3_INPUTS.json'])
    for item in subject['mathematical_files']:
        data=files['subject/frozen/'+item['path']]
        require(len(data)==item['bytes'] and digest(data)==item['sha256'],'frozen mathematical input differs')
    rules=archive_members(HERE/'assets/frozen_rules.tar.gz')
    require(set(rules)=={item['path'] for item in subject['rule_files']},'frozen rule input set differs')
    for item in subject['rule_files']:
        data=rules[item['path']]
        require(len(data)==item['bytes'] and digest(data)==item['sha256'],'frozen rule input differs')
    print('PASS unchanged 32 inventoried files plus inventory, nine mathematical inputs and seven rule inputs')
    return files,rules


def extract(files,rules,target):
    for name,data in files.items():
        path=target/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)
    for name,data in rules.items():
        path=target/'frozen_rules'/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)


def replay(target):
    author=target/'subject/frozen/collatz/theory/g0_cycles/L620_corner_crossing_survival_density/evidence'
    jobs=[
        (target/'keepers/v3_keeper.py',[],0,'V3 KEEPER RESULT: ALL LEGS PASSED'),
        (target/'keepers/v3_keeper.py',['--negative'],0,'NEGATIVE RESULT: ALL MUTATIONS FLIPPED'),
        (author/'main.py',[],0,'ALL CHECKS PASSED'),
        (author/'sigma3_exact.py',[],0,'RESULT: ALL CHECKS PASSED'),
        (author/'sigma3_exact.py',['--mutate'],1,'ANCHOR-sigma1'),
        (author/'bracket_check.py',[],0,'RESULT: PASS (20/20 checks)'),
        (author/'bracket_check.py',['--control','skip-survivor'],1,'CONTROL_FLIPPED'),
        (author/'bracket_check.py',['--control','unsafe-width'],1,'CONTROL_FLIPPED'),
    ]
    for script,flags,expected,marker in jobs:
        result=subprocess.run([sys.executable,'-I','-S',str(script),*flags],cwd=target,capture_output=True,text=True,timeout=180)
        print(result.stdout,end='')
        if result.stderr:
            print(result.stderr,end='',file=sys.stderr)
        require(result.returncode==expected and marker in result.stdout,'frozen replay outcome differs: '+script.name+' '+str(flags))
    print('PASS all eight fresh frozen evidence and control invocations; no grading asserted')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-custody',action='store_true')
    parser.add_argument('--extract',type=Path)
    args=parser.parse_args()
    files,rules=custody()
    if args.extract:
        args.extract.mkdir(parents=True,exist_ok=False)
        extract(files,rules,args.extract)
        print('Extracted unchanged subject and review inputs to',args.extract)
    if args.check_custody:
        return
    with tempfile.TemporaryDirectory(prefix='l620_repaired_replay_') as temporary:
        target=Path(temporary)
        extract(files,rules,target)
        replay(target)


if __name__=='__main__':
    main()

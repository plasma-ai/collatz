"""Fresh construction checks, including the complete height-28 native census.

Compile C++17 into ignored output, cross-check its height-22 counts against
the independent Python enumerator, then check exact maximum costs, moments,
signed increments, carry-language collisions and the original controls.
No cached success or retained census is used as an input.
"""
from pathlib import Path
import json
import os
import shlex
import subprocess

from construction_checks import collisions, dag, explicit_state_collision, replay
from carry_count import large, small
from carry_reveal import census as carried_census, original_control_checks
from check_cost import check
from moment_norm import census as moment_census, uniform_constants
from source_norm import boundary_check, need

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'


def main():
    OUT.mkdir(exist_ok=True)
    data=dict(replay=replay(), collisions=collisions(), dag=dag(),
              explicit_state_collision=explicit_state_collision())
    (OUT/'construction_checks.json').write_text(json.dumps(data,indent=2))
    counts=dict(small_native_checks=small(),large=large())
    need(counts['large'][-1]['count_exceeds_HIGH_plus_reference_envelope'],
         'balanced unconditional cell count at height 2000')
    (OUT/'carry_count.json').write_text(json.dumps(counts,indent=2))
    constants=uniform_constants()
    (OUT/'moment_constants.json').write_text(json.dumps(constants,indent=2))

    compiler=shlex.split(os.environ.get('CXX','c++'))
    executable=OUT/'native_cost'
    subprocess.run([*compiler,'-O3','-std=c++17',str(HERE/'native_cost.cpp'),
                    '-o',str(executable)],check=True)
    boundary_check()
    rows=[]
    for h in (20,22,24,26,28):
        prefix=OUT/f'fine{h}'
        command=[str(executable),str(h),'4','8',str(prefix)]
        if h==20:
            command.append('reveal')
        subprocess.run(command,check=True)
        path=prefix.with_suffix('.tsv')
        rows.append(dict(cost=check(path),moment=moment_census(path)))
    carried=[carried_census(h) for h in (4,8,12)]
    for h,m,r in [(75,73,3558041424740990114919),
                  (90,88,8261535110399321114279479)]:
        xs=[r+(1<<m)*q for q in range(4,8)]
        carried.append(carried_census(h,xs,'conditional cell, not whole height'))
    carried.append(carried_census(8,sign=-1,label='complete minus-sign algebra check'))
    (OUT/'carry_reveal.json').write_text(json.dumps(
        dict(census=carried,originals_controls=original_control_checks()),indent=2))
    print('PASS exact carry-state failures, native finite costs, conditional moment constants and initial carry norm. Native global transport and descent remain open.')


if __name__=='__main__':
    main()

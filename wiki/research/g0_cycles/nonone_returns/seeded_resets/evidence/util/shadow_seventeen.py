"""First test of the exact one-sided R2 subsystem, 3z-17.

Every starting odd z <= bound at a block boundary is followed until it
leaves the paired grammar or reaches an already classified state. Guards
are recorded as unresolved, never as escape. Cycles are explicit witnesses.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from outputs import output_path


def row(z):
    n = 3 * z - 17
    if n <= 0:
        return None
    a = (n & -n).bit_length() - 1
    if a not in (1, 2):
        return None
    return (n // 2**a, a)


def block(z):
    w = []
    for _ in range(3):
        out = row(z)
        if out is None:
            return None
        z, a = out
        w.append(a)
        if a == 2:
            break
    if w[-1] != 2:
        return None
    out = row(z)
    if out is None or out[1] != 2:
        return None
    return (out[0], tuple(w + [2]))


def run(bound):
    fate, depth = ({}, {})
    cycles, unresolved = ([], [])
    longest = (0, None)
    for start in range(1, bound + 1, 2):
        if start in fate:
            continue
        path, seen = ([], {})
        z = start
        terminal = "exit"
        while z not in fate:
            if z in seen:
                cyc = path[seen[z] :]
                terminal = "cycle" + str(len(cycles))
                cycles.append(cyc)
                for zz, w in cyc:
                    fate[zz] = terminal
                    depth[zz] = 0
                path = path[: seen[z]]
                break
            seen[z] = len(path)
            out = block(z)
            if out is None:
                fate[z] = terminal
                depth[z] = 0
                break
            zz, w = out
            path.append((z, w))
            z = zz
            if len(path) > 10000 or z.bit_length() > 1024:
                unresolved.append((start, z, len(path)))
                terminal = "unresolved"
                break
        if z in fate:
            terminal = fate[z]
        length = depth.get(z, 0)
        for zz, w in reversed(path):
            length += 1
            fate[zz] = terminal
            depth[zz] = length
            if length > longest[0]:
                longest = (length, zz)
    report = {
        "bound": bound,
        "classified": len(fate),
        "cycles": cycles,
        "unresolved": unresolved,
        "longest": longest,
    }
    zz = longest[1]
    trace = []
    for _ in range(longest[0] + 1):
        out = block(zz)
        if out is None:
            trace.append((zz, None))
            break
        znext, w = out
        trace.append((zz, w))
        zz = znext
    report["longest_trace"] = trace
    if unresolved or cycles != [[(73, (1, 1, 2, 2))]] or longest != (6, 400101):
        raise AssertionError("declared finite shadow survey changed")
    output_path("shadow_seventeen.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    run(int(sys.argv[2]) if len(sys.argv) > 2 else 2000000)

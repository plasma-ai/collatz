"""Planted controls: mutate a copy of the author harness and see whether it fails.

The author harness is the frozen copy of the card's evidence/main.py as it stood
on 2026-09-18, retained under the evidence's assets/frozen_subject/; each mutant
is written to a temporary folder and removed with it."""
import subprocess, sys, pathlib, tempfile
src = (pathlib.Path(__file__).resolve().parents[2] / "assets" / "frozen_subject" / "collatz" / "theory" / "spine_potential" / "L93_entry_sequence_realizer" / "evidence" / "main.py").read_text()
plants = {
 "P1 connector default c=v_1": ("c = (V[0] + 1) if connector is None else connector", "c = V[0] if connector is None else connector"),
 "P2 floor instead of ceil for m_i": ("ms = [-(-d // sigma) for d in depths]  # ceil", "ms = [d // sigma for d in depths]"),
 "P3 wrong rho (extra factor 2)": ("rho += b * a ** (P - 1 - j) * 2 ** e", "rho += b * a ** (P - 1 - j) * 2 ** (e + 1)"),
 "P4 wrong class residue (+2^e)": ("r, e = survivors[0] % 2 ** (e_new + 1), e_new", "r, e = (survivors[0] + 2 ** e_new) % 2 ** (e_new + 1), e_new"),
 "P5 depth sign error": ("return v2(n * den - num)", "return v2(n * den + num)"),
 "P6 exit compares q-1 instead of q": ("exits.append(depth(orbit[q], xw))", "exits.append(depth(orbit[q - 1], xw))"),
 "P7 entry >= without +1": ("assert ent >= m * sigma + 1 > d, (V, depths, i, ent)", "assert ent >= m * sigma > d - 1, (V, depths, i, ent)"),
}
with tempfile.TemporaryDirectory() as tmp:
    mutant = pathlib.Path(tmp) / "mutant.py"
    for name, (old, new) in plants.items():
        assert src.count(old) == 1, (name, src.count(old))
        mutant.write_text(src.replace(old, new))
        for mode in ("--quick", ""):
            r = subprocess.run([sys.executable, str(mutant)] + ([mode] if mode else []), capture_output=True, text=True, env={"PYTHONDONTWRITEBYTECODE": "1"})
            tail = (r.stderr.strip().splitlines() or r.stdout.strip().splitlines() or ["?"])[-1][:110]
            print(f"{name:38s} mode={mode or 'full':7s} exit={r.returncode}  {'CAUGHT' if r.returncode else 'NOT CAUGHT'}  | {tail}")

---
name: library/mazur_2026_natural_density_log_time/formalization
title: "Formalization: the ProofAtlas Lean package"
desc: |
  The exact formal statements of ndRhinLogTimePaperPackage and
  ndRhinRawCollatzSqrtLogTimeBracket, their definitions down to the step
  maps, how they line up with Theorems 1.1, 1.2 and Corollary 1.3, the gaps
  found (fixed d = 6993/200000, never-hit versus scheduled clause,
  existential prefactors, pointwise clause outside the recorded statement),
  the two distinct commits, and the publisher's evidence kept apart from any
  corpus check. Not an independent fidelity audit.
tags: []
sources: []
created: 2026-09-09T23:13:06Z
updated: 2026-09-10T01:22:50Z
---

# Formalization: the ProofAtlas Lean package

[[library/mazur_2026_natural_density_log_time/_index|Source digest]]

## What the paper says about its formalization

Section 8 (page 16) names the paper-facing import
`import Erdos1135.ND.LogTime.Paper` and says that the parametric all-d rate
and fixed-target declarations, their exact rational specialization, the
bundled paper theorem and the raw-clock bracket "expose all claims made in
the abstract"; that the timed bundle implies the previously frozen untimed
natural-density theorem by set inclusion and density squeeze, so the untimed
result is not re-assumed; that the reused precursor formalization culminates
in `Erdos1135.Tao.taoAlmostBoundedColMin_checked`, the strict orbit-minimum
form of Tao's theorem; that the theorem-bearing source is frozen at Git
commit `f386357d453ac4dcf91242b76252d88a5a729906` (also printed on page 1),
with the complete formalization and replay materials available from
https://proofatlas.ai/sources/natural-density-log-time-collatz/; that it
uses Lean `v4.30.0-rc2` and Mathlib commit
`5450b53e5ddc75d46418fabb605edbf36bd0beb6`; and that at this exact frozen
commit the full paper closure was cold-built in a fresh clone and replayed
by `leanchecker --verbose`, the cited declarations using only `propext`,
`Classical.choice` and `Quot.sound`, with no `native_decide` trust point,
placeholder or project Collatz-conjecture axiom in their dependency cone.
Appendix F (pages 25–27) maps twenty-eight theorem-bearing surfaces to
declarations and modules, gives the reproduction sequence
`lake exe cache get`, `lake build Erdos1135.ND.LogTime.Paper`,
`lake env leanchecker --verbose Erdos1135.ND.LogTime.Paper`, warns against
`lake update`, and repeats the axiom report, adding that `leanchecker` is
not an independent theorem prover. Appendix E (pages 24–25) describes the
Rhin reconstruction and prints the size, 37204 bytes, and the SHA-256
`b7a0854e378a8a519f411bf4b3fd3693bf7b4454f472d1195ee2fcfd3b231e01` of the
generated certificate file `Erdos1135/NumberTheory/Rhin/RemainderCells.lean`.

## The distribution read here

The publisher's checked-source distribution
`natural-density-log-time-collatz-checked-source-ca3dd0d63920`, the ZIP the
formalization page links as the complete checked Lean source, is pinned to
source commit `ca3dd0d63920411213403092aecc6946619eb082`. It holds 605
files: 599 Lean files under `Erdos1135/` and `FormalConjectures/`, `LICENSE`
(Apache-2.0), `NOTICE` (naming Advameg, Inc., 2026),
`proofatlas-continuation.json`, `proofatlas-source-manifest.json` and two
evidence records under `proofatlas-evidence/`; the 604 files listed by the
manifest total 8,441,407 bytes. The retained
[corpus archive](proofatlas_checked_source_ca3dd0d63920.tar.gz) contains all
605 files unchanged, totaling 8,713,038 bytes including the manifest. This is
a corpus packaging of the held extracted release, not the original publisher
ZIP. [source_provenance.json](source_provenance.json) records its exact byte
identity, packaging recipe and the static boundary for native adaptation.

The source commit `ca3dd0d63920411213403092aecc6946619eb082` is recorded as
`packageCommit` and `sourceRightsCommit` in the manifest, as
`sourceRights.licenseCommit` in the continuation record and as
`reproducibility.packageCommit` in both evidence records. The artifact ids
are `artifact.known-nd-rhin-log-time.paper-package.v002` and
`artifact.known-nd-rhin-log-time.raw-sqrt-bracket.v002`, with statement ids
`statement.known-nd-rhin-log-time.paper-package.v002` and
`statement.known-nd-rhin-log-time.raw-sqrt-bracket.v002` under the
formalization target `target.known.nd-rhin-log-time-paper.v001`. The main
file `Erdos1135/ND/LogTime/Paper.lean` has 9,536 bytes and SHA-256
`040eae84c87d52a042c53574a44533091e453b3d0f409d81dd5e951ba294012a`, which is
also the `sourceArtifactHash` of both evidence records. The manifest
`proofatlas-source-manifest.json` has SHA-256
`b5d846a160012e3664ec78c8bfba26c2555f1925672e1363f81fb5e10b0080f1`, and its
604 per-file SHA-256 digests and byte counts all agree with the files. The
whole tree has digest
`e52490b5f4878108f72f3048cf65bed47c79a1b922856a03f8ad215b240ee87c`, computed
as the SHA-256 of the text made of one newline-terminated line
`<sha256>  <path>` (two spaces; path relative to the distribution root) for
each of the 604 manifest-listed files and one such line for
`proofatlas-source-manifest.json` itself, the 605 lines sorted bytewise; in
shell, `shasum -a 256` over those 605 paths, piped through `LC_ALL=C sort`
and then `shasum -a 256`.

The manifest records `externalDependenciesIncluded: false`: no lakefile,
`lean-toolchain` or `lake-manifest.json` is shipped, so the tree does not
build standalone, and the Mathlib commit the paper names cannot be checked
from it; the evidence records give only
`leanToolchain: leanprover/lean4:v4.30.0-rc2` and the dependency-lock hash
`sha256:aa7f99b338983e074e0009a6fe45ff5b326f98249788d4fb45e52020c00b6917`.
The file `Tao/AlmostBounded.lean` and the name
`taoAlmostBoundedColMin_checked` that Section 8 gives for the Tao precursor
endpoint occur nowhere in the distribution, which is the import closure of
`Paper.lean`; the Tao lane it does contain (`Erdos1135/Tao/`: the directories
`Section3`, `Section5`, `Section6`, `Syracuse`, `Probability`, `Fourier`,
`Renewal`, `Density` and the files `ColMin.lean`, `Section3.lean`,
`Statement.lean`, `ThresholdAssembly.lean`) defines
`TaoAlmostBoundedStatement` only as a `Prop` target, never asserted. The Rhin
reconstruction of Appendix E is present (`Erdos1135/NumberTheory/Rhin/`,
fourteen files), and the distributed `RemainderCells.lean` has exactly the
size and SHA-256 the paper prints, a per-file match that is evidence about
that one file only. Of the declarations named in the twenty-eight Appendix F
entries, every one was found in the module the paper names except the
precursor endpoint of entry (1).

## Retained archive and byte reproduction

The corpus archive has 1,550,748 bytes and SHA-256
`b791776bfcc55363f0e12290b78425735a12fea8bf9babbcba19fece45eb025f`. Its POSIX
ustar members use the original relative file paths in bytewise path order,
with no enclosing directory or directory entries; every member has mode 0644,
uid/gid and mtime zero, and empty owner/group names. Gzip uses level 9, mtime
zero and no filename. The provenance record gives the uncompressed tar hash
and the Python/zlib versions used to encode it. All source bytes, including
`LICENSE`, `NOTICE`, the manifest, continuation and two publisher evidence
records, survive this normalization of archive metadata.

From the repository root, the following standard-library recipe checks every
manifest entry and the full tree, then recreates the normalized tar and gzip
in memory. It needs no external source directory and executes none of the
packaged code. Exact gzip reproduction uses the recorded compressor
(Python 3.12.13, zlib 1.2.12); the source-tree and uncompressed-tar hashes
also identify the contents independently of gzip encoding.

```sh
uv run --no-sync python - <<'PY'
import gzip
import hashlib
import io
import json
import pathlib
import tarfile

source_home = pathlib.Path("collatz/library/mazur_2026_natural_density_log_time")
provenance = json.loads((source_home / "source_provenance.json").read_bytes())
record = provenance["archive"]
data = (source_home / record["file"]).read_bytes()

def check(condition, message):
    if not condition:
        raise SystemExit(message)

check(len(data) == record["bytes"], "Archive byte count mismatch")
check(hashlib.sha256(data).hexdigest() == record["sha256"], "Archive hash mismatch")
with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
    members = archive.getmembers()
    check(all(member.isfile() for member in members), "Non-file member")
    files = {member.name: archive.extractfile(member).read() for member in members}
check(len(files) == len(members) == provenance["source_tree"]["file_count"],
      "Missing or duplicate archive member")
manifest_name = provenance["manifest"]["path"]
manifest = json.loads(files[manifest_name])
listed = {item["path"] for item in manifest["files"]}
check(len(listed) == len(manifest["files"]) == provenance["manifest"]["listed_file_count"],
      "Manifest file count mismatch")
check(set(files) == listed | {manifest_name}, "Manifest file set mismatch")
check(sum(len(files[name]) for name in listed) == provenance["manifest"]["listed_bytes"],
      "Manifest byte count mismatch")
check(sum(map(len, files.values())) == provenance["source_tree"]["bytes"],
      "Source byte count mismatch")
records = manifest["files"] + provenance["preserved_records"]
records += [provenance["manifest"], provenance["main_source"]]
for item in records:
    body = files[item["path"]]
    check(len(body) == item["bytes"], "File byte count mismatch: " + item["path"])
    check(hashlib.sha256(body).hexdigest() == item["sha256"].removeprefix("sha256:"),
          "File hash mismatch: " + item["path"])
lines = sorted(f"{hashlib.sha256(body).hexdigest()}  {name}\n".encode("utf-8")
               for name, body in files.items())
check(hashlib.sha256(b"".join(lines)).hexdigest() == provenance["source_tree"]["sha256"],
      "Source tree hash mismatch")
stream = io.BytesIO()
with tarfile.open(fileobj=stream, mode="w", format=tarfile.USTAR_FORMAT) as archive:
    for name in sorted(files, key=lambda name: name.encode("utf-8")):
        info = tarfile.TarInfo(name)
        info.size = len(files[name])
        info.type = tarfile.REGTYPE
        info.mode = 0o644
        info.uid = info.gid = info.mtime = 0
        info.uname = info.gname = ""
        archive.addfile(info, io.BytesIO(files[name]))
tar_bytes = stream.getvalue()
check(len(tar_bytes) == record["uncompressed_tar_bytes"], "Tar byte count mismatch")
check(hashlib.sha256(tar_bytes).hexdigest() == record["uncompressed_tar_sha256"],
      "Tar hash mismatch")
compressed = io.BytesIO()
with gzip.GzipFile(fileobj=compressed, mode="wb", filename="", mtime=0,
                   compresslevel=9) as archive:
    archive.write(tar_bytes)
check(compressed.getvalue() == data, "Gzip bytes differ; check the recorded compressor")
print("605 source files match; deterministic archive reproduced.")
PY
```

These are ordinary byte-integrity checks. The text inspection and alignment
limitations below keep their recorded scope; the retained publisher evidence
remains publisher evidence. Neither the missing external build configuration
nor the native ND development described below is supplied by packaging the
source. No proof standing or verification tier changes with this retention.

## Two commits, two records

The paper names the frozen proof commit
`f386357d453ac4dcf91242b76252d88a5a729906` on pages 1 and 16 and says that
commit "identifies the complete source tree" (page 16; page 26 repeats "The
commit pin identifies the complete source tree" without reprinting the id).
Every record inside the distribution names only
`ca3dd0d63920411213403092aecc6946619eb082`, and the string `f386357d` occurs
in none of its 605 files. The publisher's formalization page links the
source browser, the main file and the ZIP under `commits/ca3dd0d6…` only.
The publisher's
[release credit record](https://www.proofatlas.ai/data/releases/natural-density-log-time-collatz.json)
(schema `proofatlas.public-release-credit.v1`) is the one record naming
both: its `evidence.sourceCommits` list holds `ca3dd0d6…` and `f386357d…`
side by side, next to asset entries for the paper PDF (the held file's
SHA-256 and 253,981 bytes) and for `Paper.lean` (the SHA-256 above), and it
says nothing about how the two commits relate. The evidence records'
`collectedAt` stamps are 2026-07-17, four days before the paper's version-2
date. This card keeps the two identifiers distinct: the frozen commit is what
Section 8 claims was cold-built and replayed, the distributed commit is what
the publisher's evidence records describe, and the one byte-level agreement
observed is that `RemainderCells.lean` in the distribution has the size and
hash the paper prints for that file at the frozen commit. That match is
evidence about one file only; it does not show that the two trees agree
elsewhere or that either commit is derived from the other. Whether `ca3dd0d6`
is a descendant, an ancestor or a re-export of `f386357d` is stated by no
record read here and is not asserted.

## The exact formal statements

From `Erdos1135/ND/LogTime/Paper.lean`, namespace `Erdos1135.ND`:

```lean
theorem ndRhinLogTimePaperPackage :
    (NDM2Bounds (1 / 32000 : ℝ) (6993 / 200000 : ℝ) ∧
      ND31LogTimeBounds (6993 / 200000 : ℝ)
        ndSyracuseLogTimeConstant ∧
      ND16LogTimeStatement ndSyracuseLogTimeConstant ∧
      ND13LogTimeStatement ndCollatzLogTimeConstant) ∧
    ndSyracuseLogTimeConstant < 145 ∧
    ndCollatzLogTimeConstant < 436 ∧
    NDChainStatement
```

```lean
def rawCollatzSqrtLogTimeBracketSet : Set ℕ :=
  {N : ℕ | 0 < N ∧ ∃ m : ℕ,
    Real.log (N : ℝ) / (2 * Real.log 2) < (m : ℝ) ∧
      (m : ℝ) ≤ ndCollatzLogTimeConstant * Real.log (N : ℝ) ∧
      (m : ℝ) ≤ 436 * Real.log (N : ℝ) ∧
      ((collatzStep^[m]) N : ℝ) < Real.sqrt (N : ℝ)}

theorem ndRhinRawCollatzSqrtLogTimeBracket :
    Terras.HasNatDensity rawCollatzSqrtLogTimeBracketSet 1
```

Both agree with the `exactFormalStatement` strings of the continuation
record. The package proof term is
`⟨ndRhinLogTimeRate_sameD_6993_200000, ndSyracuseLogTimeConstant_lt_145,
ndCollatzLogTimeConstant_lt_436,
ndChainStatement_of_logTimeChainStatement unconditionalNDLogTimeChain⟩`; the
bracket proof applies the ND13 conjunct at f(N) = √N and rewrites the set
using `Tao.collatz_sqrt_hit_time_lower` and the bound 436.

## The definitions, down to the step maps

Maps. `collatzStep` is `CollatzConjecture.collatzStep`, defined in
`FormalConjectures/Wikipedia/CollatzConjecture.lean` as
`def collatzStep (n : Nat) : Nat := if Even n then n / 2 else 3 * n + 1` and
re-exported by `Erdos1135/Basic.lean`: the paper's Col, total on ℕ with
`collatzStep 0 = 0`. `Tao.syracuse` is `Terras.oddOnly`, defined in
`Erdos1135/Terras/Core/Defs.lean` as
`def oddOnly (n : ℕ) : ℕ := (3 * n + 1) / 2 ^ twoAdicExponent (3 * n + 1)`
with `def twoAdicExponent (n : ℕ) : ℕ := n.factorization 2`, and aliased in
`Erdos1135/Tao/Syracuse/Defs.lean`: the paper's Syr on odd inputs; on even
inputs it returns 3n + 1, which the paper notes (page 5) is not the
odd-to-odd map, and every consumed statement carries an odd guard. `f^[m]` is
m-fold iteration, natural division is floor division, and the casts
`(… : ℝ)` compare iterates with real thresholds.

Density and growth. `Terras.HasNatDensity (s : Set ℕ) (d : ℝ) : Prop` is
`Tendsto (fun N : ℕ => natCountingRatio s N) atTop (nhds d)`, with
`natCountingRatio s N = (natCount s N : ℝ) / (N : ℝ)` and `natCount s N` the
number of n < N in s (`Nat.count` under classical decidability): the
half-open count of display (7). `HasOddRelativeNatDensityOne (S : Set ℕ)` is
`Terras.HasNatDensity {N : ℕ | Odd N ∧ N ∈ S} (1 / 2 : ℝ)`: display (8).
`Tao.GrowsToInfinity (f : ℕ → ℝ)` is `Tendsto f atTop atTop`, and
`Tao.GrowsOnOddsToInfinity f` is `Tendsto (fun m : ℕ => f (2 * m + 1)) atTop
atTop`. The fixed-target count uses `natCountLE S X := Terras.natCount S (X +
1)`, the inclusive count on [0, X], and `natCountLEReal S x := natCountLE S
(Nat.floor x)` (`Erdos1135/ND/Conventions.lean`): the inclusive count through
⌊x⌋ of display (4).

Timed statements, from `Erdos1135/ND/LogTime/Statement.lean`:

```lean
def oddSyracuseLogTimeBadSet (Ctime : ℝ) (N0 : ℕ) : Set ℕ :=
  {N | 0 < N ∧ Odd N ∧
    ¬ ∃ m : ℕ,
      (m : ℝ) ≤ Ctime * Real.log (N : ℝ) ∧
        (Tao.syracuse^[m]) N ≤ N0}

noncomputable def oddSyracuseLogTimeBadRatio
    (Ctime : ℝ) (N0 : ℕ) (x : ℝ) : ℝ :=
  (natCountLEReal (oddSyracuseLogTimeBadSet Ctime N0) x : ℝ) / x

def ND31LogTimeBounds (c Ctime : ℝ) : Prop :=
  ∃ C : ℝ, 0 ≤ C ∧
    ∀ (N0 : ℕ) (x : ℝ), 2 ≤ N0 → 2 ≤ x →
      oddSyracuseLogTimeBadRatio Ctime N0 x ≤
        C * Real.rpow (Real.log (N0 : ℝ)) (-c)

def ND16LogTimeStatement (Ctime : ℝ) : Prop :=
  ∀ f : ℕ → ℝ,
    Tao.GrowsOnOddsToInfinity f →
      HasOddRelativeNatDensityOne
        {N : ℕ | ∃ m : ℕ,
          (m : ℝ) ≤ Ctime * Real.log (N : ℝ) ∧
            ((Tao.syracuse^[m]) N : ℝ) < f N}

def ND13LogTimeStatement (Ctime : ℝ) : Prop :=
  ∀ f : ℕ → ℝ,
    Tao.GrowsToInfinity f →
      Terras.HasNatDensity
        {N : ℕ | 0 < N ∧ ∃ m : ℕ,
          (m : ℝ) ≤ Ctime * Real.log (N : ℝ) ∧
            ((collatzStep^[m]) N : ℝ) < f N} 1
```

Transport, from `Erdos1135/ND/Statement.lean`:

```lean
def NDM2Bounds (cHit cTr : ℝ) : Prop :=
  ∃ CHit CTr x0 : ℝ,
    0 ≤ CHit ∧ 0 ≤ CTr ∧ 2 ≤ x0 ∧
      ∀ (x : ℝ), x0 ≤ x →
        ∀ (hx : 1 ≤ x) (branch : Tao.TaoSection5SourceBranch),
          let y := transportSourceY x branch
          ∃ hwindow : (oddBlock y).Nonempty,
          ∃ hmass : 0 < Tao.logFinsetMass (oddBlock y),
            uniformNoHitProbability x y hwindow ≤
                CHit * Real.rpow x (-cHit) ∧
              passFullL1 x y hx hwindow hmass ≤
                CTr * Real.rpow (Real.log x) (-cTr)
```

Its constituents, from `Erdos1135/ND/Conventions.lean` and the Tao lane:
`Tao.TaoSection5SourceBranch` has the two constructors `alpha` and
`alphaSq`, and `transportSourceY x` sends them to `x ^ alpha` and
`x ^ (alpha ^ 2)` with `alpha = Tao.taoAlpha = 1001 / 1000`, the paper's two
branches y ∈ {x^α, x^{α²}}; `oddBlock y = Tao.taoNyOddWindow y alpha` is the
finset of odd naturals in the inclusive interval from `Nat.ceil y` to
`Nat.floor (y ^ alpha)`, the paper's B_y; `Tao.logFinsetMass S` sums
`logNatWeight n`, which is 1/n for n ≥ 1 and 0 at n = 0, so `logOddBlockPMF`
is the paper's L_y and `uniformOddBlockPMF` its U_y; `passLocationOrOne x N
hx` is the first Syracuse iterate at most ⌊x⌋, or 1 when the orbit never
comes down to ⌊x⌋, the paper's totalized Pass_x; `uniformNoHitProbability x
y hwindow` is the uniform probability of `¬ Tao.syracuseHitsAtMostReal N x`,
that is of the Syracuse orbit never reaching x at any time; and `passFullL1`
is `Tao.taoTV p q = Σ_a |p a − q a|` between the two pushforward laws, the
full ℓ^1 of display (10).

The untimed chain, from `Erdos1135/ND/Statement.lean`: `NDChainStatement` is
`∃ cHit cTr : ℝ, 0 < cHit ∧ 0 < cTr ∧ NDM2Bounds cHit cTr ∧ ND31Bounds cTr ∧
ND16Statement ∧ ND13Statement`, where `ND31Bounds c` is the same bound for
the untimed bad set `{N : ℕ | 0 < N ∧ Odd N ∧ ¬ Tao.syracuseHitsAtMost N N0}`,
and `ND16Statement`, `ND13Statement` are the clock-free forms with
`Tao.syracuseHitsBelowReal N (f N)` and `Tao.collatzHitsBelowReal N (f N)`,
some iterate strictly below f N.

Clocks, from `Erdos1135/ND/LogTime/Clock.lean`,
`Erdos1135/ND/LogTime/ND13.lean`, `Erdos1135/Tao/Section3/TimeBudget.lean`
and `Erdos1135/Tao/Probability/LogWindowEndpoints.lean`:
`ndSyracuseLogTimeConstant := Tao.taoAlpha * ndSyracuseAmbientTimeConstant`,
`ndSyracuseAmbientTimeConstant` is
`Tao.taoSection3ForwardTimeConstant + 1 / (10 * Real.log 2)`,
`Tao.taoSection3ForwardTimeConstant := 1001 / (10 * Real.log 2)` and
`Tao.taoAlpha := (1001 : ℝ) / 1000`; `ndCollatzLogTimeConstant :=
collatzLogTimeConstant ndSyracuseLogTimeConstant` with
`collatzLogTimeConstant Csyr := 3 * Csyr + 1 / Real.log 2`. Unfolding, the
Syracuse clock is (1001/1000) · 1002/(10 log 2) = 501501/(5000 log 2) and
the raw clock is 3 · 501501/(5000 log 2) + 5000/(5000 log 2) =
1509503/(5000 log 2), the paper's display (3); these are the theorems
`ndSyracuseLogTimeConstant_eq_501501_div` and
`ndCollatzLogTimeConstant_eq_1509503_div` in `Paper.lean`, and the bounds
`ndSyracuseLogTimeConstant_lt_145` and `ndCollatzLogTimeConstant_lt_436`
there use `693/1000 < log 2` from Mathlib's `Real.log_two_gt_d9`.

## How the formal statement lines up with the paper, and the gaps

The alignment below is this card's reading, not an independent
whole-statement fidelity audit; the publisher's statement-alignment review is
external evidence recorded in the next section.

**Theorem 1.1 (ii) and `ND13LogTimeStatement ndCollatzLogTimeConstant`.**
Same quantifiers (∀ f, growth on all of ℕ, then natural density one of the
set of positive N with some m ≤ C_Coll log N and Col^m(N) < f(N)), same
half-open density, same strict hit, same map. The clock is the definition
unfolded above; its closed form (3) is a separate theorem in `Paper.lean`,
not a conjunct of the package. Aligned.

**Theorem 1.1 (i) and `ND16LogTimeStatement ndSyracuseLogTimeConstant`.**
Growth along the odds is `f (2 * m + 1) → ∞`; the odd-relative density is the
ambient density 1/2 of the odd members, exactly display (8); the odd guard
sits in `HasOddRelativeNatDensityOne`, so the values of the total `oddOnly`
on even inputs are never consumed. Aligned.

**"Moreover, C_Syr < 145, C_Coll < 436" and the two inequality conjuncts.**
Aligned.

**Theorem 1.2 and `ND31LogTimeBounds d ndSyracuseLogTimeConstant`.** For a
fixed d the definition is display (4) clause by clause: N_0 ≥ 2 an integer,
x ≥ 2 real, the inclusive count through ⌊x⌋ with the positive odd guard, the
bad event "no m ≤ C_Syr log N with Syr^m(N) ≤ N_0", the bound
C (log N_0)^{-d} with C existential and nonnegative. Gap, the exponent: the
package fixes d = 6993/200000, in
`ND31LogTimeBounds (6993 / 200000 : ℝ) ndSyracuseLogTimeConstant` and in
`NDM2Bounds (1 / 32000 : ℝ) (6993 / 200000 : ℝ)`; the ND16 and ND13
conjuncts carry no d. The quantifier "for every real d with 0 < d < 5/143" of
Theorem 1.2 is not in the recorded statement. The d-general theorem exists in
the tree, in `Erdos1135/ND/LogTime/RhinUnconditional.lean`:
`theorem ndRhinLogTimeRate_sameD (d : ℝ) (hd : 0 < d) (hdCap : d < 5 / 143)`
concludes exactly the four-conjunct block of the package with `d` in place of
`6993 / 200000`; it is fed by `ndRhinND31LogTimeBounds_sameD` with the same
hypotheses (`ND31.lean`) and by `ndA5ReferenceNDM2Bounds_sameD` under a
`PhaseGap c kappa` hypothesis with `d < 1 / 20` and `d < 1 / (2 * kappa)`
(`Discrepancy/A5ReferenceNDM2.lean`), and its specialization
`ndRhinLogTimeRate_sameD_6993_200000` (same file) applies it at 6993/200000
after checking `(5 / 143 : ℝ) - 6993 / 200000 = 1 / 28600000` by `norm_num`;
the package's proof cites that specialization. The paper itself separates the
two surfaces: the abstract (page 1) says "the exact specialization
d = 6993/200000 is retained from transport through natural counting", Theorem
1.2 says "in particular one may take d_0", Section 8 lists "the parametric
all-d rate and fixed-target declarations, their exact rational
specialization" as distinct items, and Appendix F entries (19) and (20) name
both `ndRhinLogTimeRate_sameD` and its specialization. The all-d theorems are
not among the two declarations covered by the publisher's evidence records,
whose build, axiom and no-sorry results are stated for the package and the
bracket only. Whether the recorded package statement is a faithful rendering
of Theorem 1.2 as printed is therefore a fidelity question for an independent
review: as a Lean statement it renders the specialization (5), and the
general interval is a separate, unrecorded theorem in the same tree.

**Theorem 3.1 and `NDM2Bounds (1 / 32000 : ℝ) d`.** The two source branches,
the odd block, the two laws, the totalized pass location and the full ℓ^1
match displays (9)–(10) and the setting of Section 3. Gap, the event: the
first clause of `NDM2Bounds` bounds the uniform probability of never reaching
x (`¬ syracuseHitsAtMostReal N x`), while display (12) bounds the scheduled
event T_x(U_y) > s(x); the paper (page 6) says ND-M2's weaker never-hit bound
and the stronger scheduled bound both admit the witness 184 and that equal
witnesses do not identify the events, and the scheduled bound is the separate
declaration `eventually_uniformScheduledNoHitProbability_transportSourceY_le`
in `ND/LogTime/UniformScheduledNoHit.lean`. Gap, the constants: `NDM2Bounds`
leaves C_hit, C_tr and x_0 existential; 184 and 384256 are the witnesses
supplied in the proof of `ndA5ReferenceNDM2Bounds_sameD` (its
`refine ⟨184, 384256, max 2 x0, …⟩`) and appear in the statement of
`eventually_ndA5RealSameBranchRateBounds`, not in the package statement. The
paper's "explicit and checked in the formal theorem" (page 11) refers to
those declarations.

**Corollary 1.3 and `ndRhinRawCollatzSqrtLogTimeBracket`.** The set has the
positive guard, the strict lower clock log N/(2 log 2) < m, the exact upper
clock m ≤ C_Coll log N, the coarse clock m ≤ 436 log N and the strict hit
below √N; the paper's chain C_Coll log N ≤ 436 log N is rendered as the
separate conjunct m ≤ 436 log N, which follows for N ≥ 1 from the exact clock
and `ndCollatzLogTimeConstant_lt_436`. Difference, the pointwise clause: the
corollary's second sentence, that every m with Col^m(N) < √N obeys the lower
inequality for every positive N, is the separate theorem
`Tao.collatz_sqrt_hit_time_lower` in `Tao/Syracuse/RawTimeLowerBound.lean`,
with hypotheses `0 < N` and `((collatzStep^[m]) N : ℝ) < Real.sqrt (N : ℝ)`
and conclusion `Real.log (N : ℝ) / (2 * Real.log 2) < (m : ℝ)`; it is used
inside the bracket proof but is not part of the recorded artifact statement,
and the optimality sentence is prose.

**The fourth conjunct `NDChainStatement`** has no counterpart in Theorems
1.1–1.2: it is the untimed chain the paper says is recovered by forgetting
the clocks (pages 4 and 16), proved by
`ndChainStatement_of_logTimeChainStatement` from
`unconditionalNDLogTimeChain`, whose witnesses are the exponents 1/32000 and
6993/200000 and the two clocks.

**Conventions.** ℕ includes 0 and the Collatz clauses carry `0 < N`; the
density is the half-open count of display (7) divided by N; the fixed-target
count is inclusive through ⌊x⌋, as the paper says on page 4; the clocks
compare the natural m, cast to ℝ, with C · log N in natural logarithms; f is
defined on all of ℕ in both statements, with growth along the odds expressed
through 2m + 1. No mismatch of domain, density notion, clock, threshold or
quantifier order was found in the aligned pairs; the gaps found are the fixed
exponent, the never-hit versus scheduled clause, the existential transport
prefactors, and the pointwise clause and closed-form clocks living outside
the recorded statements.

## The publisher's evidence, kept apart from corpus checks

The two evidence records under `proofatlas-evidence/` (schema
`public-site-source-evidence.v1`) report, for
`Erdos1135.ND.ndRhinLogTimePaperPackage` and
`Erdos1135.ND.ndRhinRawCollatzSqrtLogTimeBracket` respectively:
`buildStatus: passed`, `noSorryStatus: passed`, `hasSorryAx: false`,
`hasUnexpectedAxioms: false`, the axioms `Classical.choice`, `Quot.sound` and
`propext`, `allowedAxiomProfile: classical_mathlib_standard`, a recorded
build transcript, and `publicationReview.status: accepted_result_recorded`
with `statementAlignmentStatus: accepted`. The review ids are
`review.accepted.formal_evidence.hc0dfbb66728d.v001`,
`review.accepted.statement_alignment.hd017b7fb239d.v001`,
`review.accepted.result_boundary.h11e5bf3c5283.v001` and
`review.accepted.public_wording.h2ca773a544e1.v001` for the package, and
`review.accepted.formal_evidence.h6639e2723598.v001`,
`review.accepted.statement_alignment.h90e6fd1ee396.v001`, the same
result-boundary review and
`review.accepted.public_wording.h1b02137d3c9a.v001` for the bracket. The
publisher's release credit record lists the four review kinds with the
reviewer "Claude Fable 5", a pseudonymous AI actor record, and
`independenceStatus: not_asserted` for each; its formalization page says the
selected reviews "alone do not establish that proof or computation checks
were rerun". The continuation record's `nonClaims` list is the checklist the
[[library/mazur_2026_natural_density_log_time/_index|source digest]] follows;
its Terras item is the publisher's boundary, not a statement of the paper.

This is the publisher's evidence about its own build of the distributed
commit. It is distinct from any check made here: the Lean sources were read
as text, no build was attempted (the tree does not build standalone), and no
kernel, axiom or statement check of this development has been run in the
corpus. `collatz gate --lean` checks the corpus's own Lean project, which
imports no `Erdos1135` module and contains no declaration of this
development's ND transport, rate or `ND/LogTime` layers, none of its clock
constants and no copy of `Paper.lean`. The one timed declaration it does
hold is `collatz_iterate_syracuseValuationTime`, the odd-source case (a = 0)
of display (56), which L715 retains in `Time/LogTimeBridge.lean` from the
shared `Erdos1135/Tao/Syracuse/LogTimeCollatzBridge.lean`, the Section 6
bridge module that `ND/LogTime/ND13.lean` imports and whose theorems
Appendix F entries (22) and (23) name; neither of those two theorems is
retained. No corpus claim adapts or pins the two recorded declarations or
the theorems named above. The native
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
belongs to the sibling positive-density paper and was adapted from that
paper's release commit `0aef8b0cfaaf6959500063472f2e328c60df8d54`, not from
this distribution; the two developments do share the Tao precursor
foundation that the paper says it reuses (pages 2 and 16), together with
that Section 6 bridge module: of the 383
upstream modules that L715's `Attribution/source-map.json` records by path
and SHA-256, 256 have the SHA-256 of the same-named file in this
distribution's manifest, namely 250 under `Erdos1135/Tao/` (the Fourier,
Probability, Renewal, Section 5, Section 6 and Syracuse lanes),
`Erdos1135/Basic.lean`, `Erdos1135/CollatzStep.lean`,
`Erdos1135/Terras/Core/Defs.lean`,
`Erdos1135/Terras/Density/NaturalDensity.lean` and two `ND` support files,
with proof scripts adjusted in 45 of the 256 for the corpus toolchain; the
`FormalConjectures` file beneath the `collatzStep` alias is the one
same-path module whose hash differs. L715 therefore retains
`Terras.oddOnly`, `Terras.twoAdicExponent`, `Tao.syracuse`, `Terras.natCount`
and the `collatzStep` alias as defined above, relocated to `Collatz.L715`,
from modules byte-identical to the ones read here; `Terras.HasNatDensity`,
the timed statements, the clocks, the Rhin reconstruction and the two
recorded declarations have no counterpart in L715. A corpus claim built on
this development would need its own independent whole-statement fidelity
audit, and the fixed exponent and the never-hit clause above are where such
an audit should begin.

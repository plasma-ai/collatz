---
desc: "Exact source selections, dependencies and reading depth for the L797 examination"
---

# Reading account

The examination read the complete supplied neutral extraction, prepared on
2026-10-20, and no original uncut mathematical subject files. The table below
names original repository-relative provenance, the selected source sections,
and the actual retained text. The source selections were supplied by a
preparer distinct from the reviewer; the reviewer did not extract source
pages with repository-history commands.

Every mathematical snapshot in this account was read in full. Reading a
selected slice in full does not mean that the entire original source page
was read or that its other conclusions are covered.

## Mathematical subject and support

| Actual snapshot | Original source and selection | Depth and role |
| --- | --- | --- |
| `assets/subject/mathematics/statement.md` | `wiki/theory/g2_divergence/L797_sign_run_rational_bound/_index.md`, statement lines 15--33 | All hypotheses and clauses (a)--(c); independently rederived and attacked |
| `assets/subject/mathematics/proof.md` | `wiki/theory/g2_divergence/L797_sign_run_rational_bound/_proof.md`, mathematical body lines 21--85 | All four steps, specializations and remarks; complete proof examination |
| `assets/subject/mathematics/scope.md` | `wiki/theory/g2_divergence/L797_sign_run_rational_bound/_index.md`, lines 98--102 through the specified I.5/(0.1) reference | Complete supplied scope; its references do not import excluded conclusions |
| `assets/subject/mathematics/ap_irrationality_support.md` | `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/_index.md`, selected portions of lines 54--62, 89--91, 122--132, 139--147, 177--180, 198--201 | Definitions, entire supplied AP construction, flip rules, anti-run estimate, density and aperiodicity support; all examined |
| `assets/subject/mathematics/ac_irrationality_support.md` | `wiki/theory/g2_divergence/L798_complement_splice_modular_selection/_index.md`, lines 14--25 through the preceding-W assertion; its `_proof.md`, lines 18--41, selected 128--133 and 159--161; `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection/_index.md`, selected lines 90--97 | Complete supplied AC construction, density/aperiodicity support and irrationality application; no assumed L798 review or selection theorem |
| `assets/subject/mathematics/coverage_boundary.md` | `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/_index.md`, selected lines 265--293 | Bounded-weight assertion and proof, countable union and scope limitation; all examined |
| `assets/subject/mathematics/seed_ledger.md` | `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index.md`, selected lines 39--55 and complete I.1 lines 59--71 | Conventions, finite binary-support fact, deposit identity and complete supplied proof; independently established |
| `assets/subject/mathematics/pair_balance_identity.md` | `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index.md`, selected lines 56--60, 99--107, complete proof lines 112--129, finite-evidence text 151--160 | Explicit morphism and whole affine U identity/proof; no injectivity or other infinite-family theorem consumed |

The inventory preserves the preparer's more detailed cut descriptions.
The uniform omission marker is `[cut]`. No standing, acceptance, novelty,
history, roadmap or prior-review sentence for L797/L798 was supplied as a
mathematical verdict or subsequently read.

## Definition and finite-evidence context

| Actual snapshot | Original source and selection | Treatment |
| --- | --- | --- |
| `assets/subject/context/l601_conventions.md` | `wiki/theory/g1_tower/L601_tape_infinitude_form/_index.md`, Vocabulary lines 93--105 and finite-support lines 119--121 | Entire selected definition interface; well-definedness and actual parity realization established in report S |
| `assets/subject/context/l601_standing.md` | Exact L601 metadata and exact L601 rows in `wiki/standing.md` and `wiki/lemmas.md`, at the frozen and preparation-time sources | Entire supplied context read; the wider proposition appearing in a ledger row is not consumed |
| `assets/subject/context/evidence_scope.md` | Selected finite usage/limitation text from the evidence `_index.md` pages beside L797, the sign-run-exclusion lead, and the complement-splice-selection lead | Entire supplied text; finite coverage and reproducibility claims checked to the scope stated in report E |
| `assets/l601_at_examination.md` | Exact selected L601 metadata, the same Vocabulary interface, and exact L601 rows displayed at verdict filing | Read at 2026-10-20T06:13:26 UTC. Definitions match the frozen slice exactly; status proved, tier 0, no standing or assumes field. Wider dependencies not consumed |

The live reading used only the fixed, no-argument helper supplied for that
purpose. No current L797/L798 standing or whole live card was displayed.
The helper's source was read in full before execution. Its internal resolution
identity is an operational record, not a mathematical citation.

## Supplied evidence source

| Actual snapshot | Original source | Depth and execution |
| --- | --- | --- |
| `assets/subject/evidence/l797/main.py` | `wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/main.py` | Whole exact source read; full default program executed; selected `runs` definition also compared with independent enumeration |
| `assets/subject/evidence/ap/main.py` | `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/evidence/main.py` | Whole exact source read; full default program executed; selected `xi_star`, `ap_word`, `runs_by_shift` definitions used in bounded comparisons |
| `assets/subject/evidence/ac/main.py` | `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection/evidence/main.py` | Whole exact source read; full default program executed; selected `base_word`, `eligible_middle`, `ac_word` definitions used in bounded comparisons |
| `assets/subject/evidence/seed/u_sections_ab.py` | `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/evidence/resolve_battery.py`, original line 1 and lines 13--343, with omission comments | Entire supplied exact prefix read and executed: helpers and sections A/B only. No original omitted C--H source was read or executed |

The full AP/AC drivers include finite modular, placement and collision checks.
Their execution did not expand the infinite mathematical read set. Likewise
the U prefix's additional finite controls do not import a general-(D,m)
theorem, a product-irrationality theorem, or any omitted exclusion proof.

The author programs require no mathematical input assets. Their deterministic
inputs are encoded in their retained source. The independent keeper's exact
input grammar, domains and choices are retained separately in
`assets/inputs.json`; its comparison inputs are the snapshots above.

## Runtime and operating context

The following 25 repository modules were permitted as runtime-only bytes.
Their identities were checked and the frozen launcher imported them; their
source was not read by the reviewer:

```text
tools/__init__.py
tools/constants.py
tools/typing.py
tools/cli/__init__.py
tools/cli/main.py
tools/cli/utils.py
tools/cli/cmd/__init__.py
tools/cli/cmd/tools.py
tools/core/__init__.py
tools/core/audits.py
tools/core/display_extinction.py
tools/core/dyadic.py
tools/core/evidence.py
tools/core/exactlog.py
tools/core/files.py
tools/core/gate.py
tools/core/harness.py
tools/core/hooks.py
tools/core/ledger.py
tools/core/maps.py
tools/core/orbits.py
tools/core/problem_claims.py
tools/core/reflint.py
tools/core/screen.py
tools/core/words.py
```

Standard-library and locked installed packages were runtime dependencies
only. The installed environment was used without installation or
synchronization. `pyproject.toml` and `uv.lock` were checked for environment
identity, not read as mathematical source. The authorized transport mapping
for `uv.lock` changed its placement, not its bytes or access restriction.
There were no encoded primary images or PDFs in this subject, and no printed
external theorem was consumed.

The operating read set was verified against its supplied identity manifest
before opening it. Actual operating reading was:

- Root `AGENTS.md`, supplied by the instruction harness; filesystem identity
  confirmed.
- `README.md`, whole.
- `docs/anatomy.md`: introduction, Claims, Evidence, Tiers, Naming and
  Collatz-specific through Problem pages; lines 1--176, 253--400, 636--705.
- `docs/verification.md`, whole, including all canonical checklist items and
  the complete report contract.
- `docs/evidence.md` and `docs/approach_vetting.md`, whole.
- `campaign/AGENTS.md` and `campaign/guides/verification.md`, whole.
- `campaign/guides/research.md`, Reading section only, lines 100--152.
- The commissioned charter and its rendered subject pin, accepted node
  configuration, and all three commissioned step instructions.
- The listed workflow, memory and messaging skill instructions; their generic
  permissions did not enlarge the sealed commission.
- The supplied README and mathematical manifest, operating and transport
  manifests, administrative launcher, and source decoder, all in full.

The operator-owned agent settings file was not read. Wrapper scripts and
other identity-only operating inputs were not opened as source. Links and
examples in operating pages were not followed into additional mathematical
material. The allowed guidance explained the examination procedure; it
supplied no premise or verdict for the mathematical subject.

## Consumption boundaries

The only external project definition interface is L601. Its wider result,
and the listed L527/L529/L577/L379 dependencies of that wider result, are
not proof premises. I.1, affine U and all AP/AC support used here are themselves
under examination. The report records their acyclic order rather than
assuming their standing.

The review does not consume the separate AC/SM exclusion, modular selection,
collision, QP/TW/automatic placement, uncountability, COL equivalence, AR
price law, general P5/L528, U injectivity or a Lean theorem. These boundaries
also apply to wording and names inside the complete supplied evidence programs.

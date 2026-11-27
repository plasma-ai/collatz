"""Replay exact local, block-source, boundary, and norm-gap tests.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/main.py

Default coverage: all declared small word grids, fixed-window completions,
256 short windows of the retained sparse source, all 256 eight-block sources,
specified two-cluster samples on three complete sources, eight terminal
sources, explicit counterexamples, and four integer controls. Uses only the
standard library and tools.Checker. Every mathematical decision is exact;
floating summaries are descriptive. Expected runtime about two minutes and
memory below 1 GiB. This finite author evidence does not prove a uniform
supplier, barrier, or integer-cycle exclusion. The analytical proofs are on
L2310-L2316. Required exponent words are retained in assets/ and the existing
sparse_sources/evidence/assets/source190537.json. Output is disposable.
"""

from fractions import Fraction
from pathlib import Path
import json
import sys

from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
from checks import CHECKER, OUTPUT, SPARSE_WORD, load, require  # noqa: E402
import local_forms, window_samples, block_forms, boundary_forms  # noqa: E402


def save(name, result):
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")
    print(name + ": exact replay completed", flush=True)
    return result


def explicit_witnesses():
    xs = local_forms.source(load("block306"))
    hs = [local_forms.fl2(x) for x in xs]
    ns = [x.numerator for x in xs]
    c = block_forms.canon((65, 73, 74), ns, hs)
    require(c == {73: 1, 65: -2, 74: 1}, "loss-six counterexample uses original coefficients")
    z = sum(v * xs[i] for i, v in c.items())
    content, _ = block_forms.contents(c, (65, 73), load("block306"))
    require(content == (0, 0), "loss-six counterexample has no forced content")
    require(all(hs[i] == 18 for i in c), "loss-six counterexample heights")
    require(2**9 <= abs(z) < 2**10, "loss-six margin fails by exact comparison")
    pair = block_forms.canon((13, 18, 19), ns, hs)
    require(pair == {13: 1, 19: -1}, "original canonical member reduces to strict pair")
    require(0 < local_forms.norm(xs[13] - xs[19]) < 1, "strict pair in block source")
    return dict(loss_six_labels=[65, 73, 74], effective_floor=9,
                strict_pair=[13, 19], norm=str(local_forms.norm(xs[13] - xs[19])))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    buffer = local_forms.growing_buffer()
    fixed = [local_forms.fixed_window(k, e) for k, e in
             [(306, 485), (15601, 24727), (190537, 301994)]]
    for row in fixed:
        require(row["forms"] == 675 and row["zeros"] == 2 and row["distinct"] == 273,
                "fixed-window exact family and nonzero norm classes")
        require(row["strict"] == row["close_gaps"] == 0 and row["min_gap_is_two"],
                "fixed-window nonstrictness and distinct norm-gap threshold")
        require(row["constant_gap_identities"] == 405, "fixed-window constant-gap classes")
    shielded = [local_forms.fixed_window(k, e, buffer["word"]) for k, e in
                [(306, 485), (15601, 24727)]]
    require(shielded[0]["strict"] == 7 and shielded[0]["close_gaps"] == 20,
            "eventual local threshold cannot be omitted")
    require(shielded[1]["strict"] == shielded[1]["close_gaps"] == 0,
            "larger protected-window completion")
    local = save("local_forms", dict(
        pair_tails=local_forms.pair_tails(),
        separated=local_forms.separated_forms(), clustered=local_forms.clustered_forms(),
        slope=local_forms.slope_factorization(), phase=local_forms.height_permutation(),
        occupancy=local_forms.balanced_height_occupancy(),
        fixed_windows=fixed, growing_buffer=buffer, shielded_windows=shielded,
        controls=local_forms.controls()))
    require(local["occupancy"]["factor_two_comparable_slopes"] == 164,
            "balanced-word failure of constant-neighbour justification")
    require(local["phase"]["height_at_70"] == [51, 31], "interior permutation witness")
    window = save("window_samples", window_samples.main())
    require(window["canonical"] == 2560 and window["bounded"] == 216,
            "256 complete sampled short-window packets")
    require(window["formal_zero"] == 8 and window["constant"] == 1
            and window["nonconstant"] == window["single_cluster_theorem_pass"] == 2767,
            "short-window constants, zeros, and margin coverage")
    require(window["strict"] == window["nonformal_zero"] == 0,
            "short-window sample exclusions only")
    save("explicit_witnesses", explicit_witnesses())
    save("block_law", dict(green=block_forms.flip_green_test(),
                           atoms=block_forms.block_atoms_test()))
    small = save("small_blocks", block_forms.sample(load("block306"), 2309, 160,
                                                    "fixed_sum_random_blocks"))
    require(small["packets"] == 317 and small["canonical"] == 1268
            and small["bounded"] == 3668 and small["strict"] == 1,
            "small block-source sampled coverage and strict member")
    old = save("sparse_clusters", block_forms.sample(json.loads(SPARSE_WORD.read_text()),
                                                     2310, 24, "retained_sparse_source"))
    require(old["packets"] == 48 and old["canonical"] == 192 and old["bounded"] == 392
            and old["nonconstant"] == 564 and old["strict"] == 0,
            "retained sparse-source two-cluster sample")
    large_word = load("block190537")
    require(len(large_word) == 190537 and sum(large_word) == 301994
            and large_word[-1] == 16190, "large block-source exact word domain")
    require(all(large_word[i:i+2] in ([1, 2], [2, 1])
                for i in range(0, len(large_word)-1, 2)), "every free block is 12 or 21")
    large = save("large_blocks", block_forms.sample(large_word, 2312, 40,
                                                    "large_fixed_sum_blocks", high_only=True))
    require(large["packets"] == 80 and large["canonical"] == 320 and large["bounded"] == 896,
            "large high-only sample coverage")
    require(large["zero_vectors"] == 39 and large["formal_zeros"] == 1
            and large["nonconstant"] == large["one_leg_high_theorem"] == 1176,
            "large sample original coefficients and high-margin theorem premise")
    require(large["strict"] == large["evaluated_zeros"] == 0,
            "large sample has no strict or nonformal zero value")
    terminal = save("terminal", boundary_forms.terminal())
    require(terminal["sources"] == 8 and terminal["canonical"] == 160
            and terminal["bounded"] == 11760, "terminal finite presentation coverage")
    require(terminal["zero_vectors"] == 72 and terminal["root_zero"] == 2
            and terminal["nonzero_root"] == terminal["bound_used"] == 11846
            and terminal["all_norm_strict"] == 0,
            "terminal roots and every nonzero residual valuation")
    save("small_ball", boundary_forms.real_small_ball())
    gaps = save("norm_gap_branches", boundary_forms.norm_gap_green())
    require(gaps["exact_branch_checks"] == 768
            and gaps["distinct_normalized_linear_forms"] == 366
            and gaps["nonconstant_close_gaps"] == 224,
            "norm-gap branch identities retain genuine close gaps")
    require(Fraction(9, 8)**10 > 3, "real response separation stride")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())

# Repository scripts

`scripts/` contains standalone maintenance programs. Run them from the
repository root with their documented commands.

## Maintenance programs

- `claim_carry_forward.py L<id> <base-revision> [<head-revision>]` checks clause
  (b) of the tier-2 carry-forward rule for one claim between two trees
  (`wiki/verification.md` "Exact subjects and durable evidence"): the claim's
  manifest row, surface included, and its card's statement field are unchanged,
  the toolchain and Lake pins are unchanged, and every changed module in the
  claim's import closure differs only in its comments. Exit 0 when the clause
  holds.
- `lean_comment_only.py <base> [<head>]` reports whether the Lean files that
  changed between two trees differ only in comments, the check behind the
  comment-only ruling; `claim_carry_forward.py` uses it as a helper.

The shared importable API and the gate live in `tools/`, not here. Use the root
Python project and its repository-local environment:

```sh
uv run --no-sync python scripts/claim_carry_forward.py L315 <base-revision>
```

# Repository scripts

`scripts/` contains standalone maintenance programs. Run them from the
repository root with their documented commands.

## Maintenance programs

- `claim_carry_forward.py L<id> <bound-revision> [<head-revision>]` reports
  clause (b) of the tier-2 carry-forward rule for one claim between a bound
  revision and a head revision (the working tree by default), without Lean
  (`docs/verification.md` "Exact subjects and durable evidence"). It compares
  the claim's row in `lean/Manifest.json` over every field both rows carry
  except `module`, `surface` included, the card's `statement:` field and the
  pins (the toolchain and every dependency revision in the Lake manifest). For a
  bound row without a surface, the check runs in two legs, to the first
  first-parent tree whose row carries one and from there to the head, and only
  the first leg also tests the Lake configuration and every changed module in
  the claim's import closure for a comment-only edit, a renamed module in the
  closure being a reason whatever its content. Exit 0 when the clause holds.
- `lean_comment_only.py <base> [<head>]` verifies that every changed `.lean`
  file between two revisions differs only in its comments, the
  mechanical-maintenance case of the coverage rule, with renames paired so a
  moved file is compared with its old text, and with an unreadable side, a
  construct the stripper does not follow or a move under `lean/` counted as code
  changed. Exit 0 when every changed file is comment-only.
- `rename_status_values.py` renames the problem standing values in the
  frontmatter of problem pages and claim pages, a problem's derived `status`
  `accepted` to `solved` and the claim value `solved` to `answered`; it touches
  no prose, writes nothing unless every page reads back, and supports
  `--dry-run`.

The shared importable API and the gate live in `tools/`, not here. Use the root
Python project and its repository-local environment:

```sh
uv sync --group test --group lint --group type
uv run --no-sync pre-commit install
uv run --no-sync wiki config --path wiki
uv run --no-sync wiki config --path library
uv run --no-sync wiki config --path docs
uv run --no-sync wiki config --path campaign/guides
uv run --no-sync collatz gate
```

```sh
uv run --no-sync python scripts/claim_carry_forward.py L315 <bound-revision>
```

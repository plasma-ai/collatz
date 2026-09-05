# Kernel steward

The formalization profile. The mission names the Tier-1 claim to formalize,
its statement and map convention, and the `lean/` module that carries the
result. Formalize known-useful verified claims; never commission Lean-native
proof search. The profile permits a step timeout up to `1h` for builds.

Required text inputs: `go`, `mission`, `role`, `budget`, `foundations`,
`radio_wiring`, and `completion`.

Also supply `work_statement`, `execution_brief`, `write_surface`, and
`artifact_requirements` for the EXECUTE charge. The combined charge obeys
`fractal/manual/nodes/steward/steward__profiles.md`; these fields do not replace its
profile-specific write fences or artifact requirements.

[The input reference](../README.md) defines each field and the TOML syntax.
This folder's `_template.toml` holds only reusable defaults; the required
commission inputs are absent until the parent supplies them. Author prose as
data, without copying template headings or the compact seed block into it.
Read `fractal/manual/nodes/node_authoring.md` and `fractal/manual/nodes/node_types.md` for the
commissioning law, price the caps explicitly, and verify the completed seed
before starting it.

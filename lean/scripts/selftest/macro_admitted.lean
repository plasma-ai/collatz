-- EXPECT: AUDIT PASS
-- MODE: admit
-- A tactic macro only rewrites syntax, and the proof it expands to is
-- kernel-checked; the audit must admit its parser description and
-- expander.
macro "probe_tac" : tactic => `(tactic| rfl)
theorem Collatz.probeMacro : 1 + 1 = 2 := by probe_tac

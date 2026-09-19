-- EXPECT: Collatz.probeCsimpThm (Collatz.AuditSelfTestProbe): has @[csimp]
-- A @[csimp] theorem changes what compiled code computes without
-- appearing in the kernel's dependency graph, so it could make a
-- compiler axiom's re-evaluation circular; the audit must refuse it.
def Collatz.probeSlow (n : Nat) : Nat := n
def Collatz.probeFast (n : Nat) : Nat := n
@[csimp] theorem Collatz.probeCsimpThm : @Collatz.probeSlow = @Collatz.probeFast := rfl

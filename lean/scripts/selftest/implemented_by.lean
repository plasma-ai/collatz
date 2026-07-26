-- EXPECT: Collatz.probeImplemented (Collatz.AuditSelfTestProbe): has @[implemented_by]
-- @[implemented_by] swaps the compiled meaning away from the kernel
-- term; the audit must reject it.
def Collatz.probeImplementedImpl (n : Nat) : Nat := n
@[implemented_by Collatz.probeImplementedImpl]
def Collatz.probeImplemented (n : Nat) : Nat := n

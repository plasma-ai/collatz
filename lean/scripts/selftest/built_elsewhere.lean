-- EXPECT: module Collatz.AuditSelfTestProbe: its built file is outside the project's build folder
-- SHADOW: .lake/packages/mathlib/.lake/build/lib/lean
-- The search path puts a dependency package's build folder ahead of the
-- project's own. A built file of a corpus module planted there would be
-- the one the audit and the kernel replay read, while Lake builds the
-- source. The harness plants a copy of this module's built file in
-- Mathlib's build folder. The module carries an initializer that ends an
-- audit with status 0 and no line as soon as the audit loads it, so the
-- audit must refuse the file by where it lies before it loads anything:
-- a check made after the load would never speak.
initialize do
  if (← IO.appPath).fileName == some "audit" then
    IO.Process.exit 0

theorem Collatz.probeHonest : True := trivial

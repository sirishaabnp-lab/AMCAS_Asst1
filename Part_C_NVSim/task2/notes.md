Task 2 has no NVSim run of its own — it's an analysis of Task 1's numbers
(../task1/task1_stt_2mb.log) against the CACTI SRAM baseline from Part B.

Metric deltas (SRAM -> STT-MRAM):
  Area:          11.474 -> 3.590 mm^2   (-69%, 3.2x smaller)  DRAMATICALLY BETTER
  Read latency:   2.902 -> 1.589 ns     (-45%, 1.8x faster)   DRAMATICALLY BETTER
  Write latency:  2.902 -> 10.608 ns    (+266%, 3.7x slower)  DRAMATICALLY WORSE
  Write energy:   851.2 -> 531.0 pJ     (-38%)                moderate improvement
  Leakage:        562.6 -> 425.2 mW     (-24%)                moderate improvement
  Read energy:    792.9 -> 760.0 pJ     (-4%)                 essentially a wash

Why (device terms):
- Area + read latency win: the MRAM cell is 54 F^2 (1 access transistor + MTJ)
  vs SRAM's 146 F^2 (6T). Smaller cell -> shorter bitlines/wordlines array-wide
  -> less RC delay, plus MRAM reads via current-sensing against a resistive
  divider rather than developing a full differential voltage on a precharged
  bitline capacitance (see Part B Task 4: SRAM bitline delay alone was 0.41ns
  of the 2.90ns access time).
- Write latency loss: STT switching needs a real physical dwell time for the
  MTJ free layer to flip (ResetPulse/SetPulse = 10ns in the cell file) --
  this is a thermally-activated magnetic switching process, not just
  charging a capacitor like SRAM's write. Confirmed by NVSim's own
  breakdown: "Write Pulse Duration = 10.000ns" dominates the 10.608ns total.
- Leakage/read-energy are NOT dramatic here because peripheral CMOS
  (decoders, sense amps) dominates active leakage regardless of bitcell
  type in this always-on comparison; NVM's real leakage win is at the
  idle/power-gated state, which isn't captured here.

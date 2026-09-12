#!/usr/bin/env python3
# Part B Task 4: hand-check CACTI's bitline delay for the Task 1 winner
# (2MB SRAM L2, 45nm, ED2P objective, Ndwl=4/Ndbl=2/Nspd=1) against the
# distributed-RC-line formula from Lecture 4: t_50% = 0.38 * R_sh * C_w * L^2
#
# R_sh, C_w are CACTI's OWN 45nm local-wire parameters (per bitline row),
# extracted by temporarily enabling CACTI's built-in print_g_tp() debug dump
# (main.cc:261, reverted afterward -- see git history / session notes).
# L (rows per bitline) is derived analytically from CACTI's own subarray-
# sizing formula (parameter.cc:1935-1936, DynamicParameter::calc_subarr_rc):
#   num_r_subarray = ceil(capacity_per_die / (nbanks * block_sz * assoc * Ndbl * Nspd))

capacity   = 2_097_152   # bytes, Task 1 winner
nbanks     = 4           # UCA bank count (cache.cfg)
block_sz   = 64           # bytes
assoc      = 8
Ndbl       = 2            # Task 1 winner's own organization
Nspd       = 1

L = capacity // (nbanks * block_sz * assoc * Ndbl * Nspd)
print(f"L (rows per bitline) = {L}")   # -> 512, matches the lecture's own
                                        # "512 cells has been the industry
                                        # answer for twenty years" (slide 10)

cell_h    = 0.657          # um,  g_tp.sram.b_h  (== cell.h: our cfg has
                            #      1 RW port only, so the extra per-port
                            #      pitch term in parameter.cc's cell.h
                            #      formula is zero)
R_per_um  = 4.20238         # ohm/um,  g_tp.wire_local.R_per_um  (45nm local wire)
C_per_um  = 2.58017e-16     # F/um,    g_tp.wire_local.C_per_um  (45nm local wire)

r_row = cell_h * R_per_um   # ohm per row  (== "R_sh" per unit length, in
                             # CACTI's own units: mat.cc's r_b_metal)
c_row = cell_h * C_per_um   # F per row    (== "C_w" per unit length: C_b_metal)

t50 = 0.38 * r_row * c_row * L**2

print(f"r_row = {r_row:.4f} ohm/row")
print(f"c_row = {c_row*1e15:.4f} fF/row")
print(f"R_total (wire only) = {r_row*L:.2f} ohm")
print(f"C_total (wire only) = {c_row*L*1e15:.2f} fF")
print(f"hand-calc t_50% = 0.38 * R * C * L^2 = {t50*1e9:.4f} ns")

cacti_reported = 0.406901  # ns, data-array Bitline delay,
                            # ~/asst1/Part_B_CACTI/results/cache_task1_results.txt
print(f"CACTI reported bitline delay = {cacti_reported} ns")
print(f"CACTI / hand-calc ratio = {cacti_reported/(t50*1e9):.2f}x")

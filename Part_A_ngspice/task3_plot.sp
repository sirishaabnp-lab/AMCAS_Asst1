* AMCAS Task 3 - VDD sweep and DeltaV plot

.include 45nm_bulk.txt $ PTM BSIM4 card

.param VDD=1.1
.param VBL='VDD'

.options reltol=1e-6 abstol=1e-12 vntol=1e-9

Vdd vdd 0 'VDD'
Vwl wl 0 PWL(0 0 1n 0 1.05n 'VDD')

MP1 qb q vdd vdd pmos W=0.15u L=0.045u
MN1 qb q 0 0 nmos W=0.20u L=0.045u

MA1 bl wl q 0 nmos W=0.16u L=0.045u
MA2 blb wl qb 0 nmos W=0.16u L=0.045u

MP2 q qb vdd vdd pmos W=0.15u L=0.045u
MN2 q qb 0 0 nmos W=0.20u L=0.045u

Cbl bl 0 180f IC='VBL'
Cblb blb 0 180f IC='VBL'

.ic v(q)=0 v(qb)='VDD'

.control

* Store sweep results
let vdd_sweep = vector(11)
let dv_sweep = vector(11)

let idx = 0

foreach val 0.60 0.65 0.70 0.75 0.80 0.85 0.90 0.95 1.00 1.05 1.10

    alterparam VDD=$val
    reset

    tran 1p 4n 0 1p uic

    meas tran bl_2n FIND v(bl) AT=2n
    meas tran blb_2n FIND v(blb) AT=2n

    let delta_v = blb_2n - bl_2n

    let vdd_sweep[idx] = $val
    let dv_sweep[idx] = delta_v

    let idx = idx + 1

end

* Plot DeltaV versus VDD
plot dv_sweep vs vdd_sweep

.endc
.end

* AMCAS Task 3 - VDD sweep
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

* Create output file
echo VDD BL_2ns BLB_2ns DeltaV > sweep_results.txt

* VDD sweep: 0.60 V to 1.10 V in 50 mV steps
foreach vdd 0.60 0.65 0.70 0.75 0.80 0.85 0.90 0.95 1.00 1.05 1.10

    alterparam VDD=$vdd
    reset

    tran 1p 4n 0 1p uic

    meas tran bl_2n FIND v(bl) AT=2n
    meas tran blb_2n FIND v(blb) AT=2n

    let delta_v = blb_2n - bl_2n

    echo $vdd $&bl_2n $&blb_2n $&delta_v >> sweep_results.txt

end

.endc
.end

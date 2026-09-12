#!/usr/bin/env bash
set -uo pipefail
cd ~/asst1/Part_E_Gem5
GEM5=~/asst1/gem5/build/X86/gem5.opt
SE=~/asst1/gem5/configs/deprecated/example/se.py
GAPBS=~/asst1/gapbs
GRAPHS=~/asst1/Part_E_Gem5/graphs
mkdir -p runs

# tag  l2_size  hit_latency
configs=(
  "sram_ours 2MB 6"
  "mram_ours 8MB 4"
  "sram_pdf  2MB 7"
  "mram_pdf  8MB 14"
)

run_one () {
  local tag=$1 kern=$2 l2size=$3 lat=$4 graph=$5 ff=$6
  local outtag="${kern}_${tag}"
  echo "=== START $outtag $(date) ==="
  "$GEM5" --outdir=runs/$outtag "$SE" \
    --cpu-type=O3CPU --caches --l2cache \
    --l1d_size=32kB --l1i_size=32kB \
    --l2_size=$l2size --l2_assoc=8 --l2-hit-latency=$lat \
    --mem-type=DDR4_2400_8x8 --mem-size=4GB \
    --fast-forward=$ff \
    --cmd=$GAPBS/$kern --options="-f $graph -n 2" \
    > runs/$outtag.log 2>&1
  echo "=== DONE $outtag exit=$? $(date) ==="
}

for c in "${configs[@]}"; do
  read -r tag l2size lat <<< "$c"
  run_one "$tag" bfs "$l2size" "$lat" "$GRAPHS/kron18.sg" 23157198
done

for c in "${configs[@]}"; do
  read -r tag l2size lat <<< "$c"
  run_one "$tag" sssp "$l2size" "$lat" "$GRAPHS/kron18.wsg" 147496370
done

echo "ALL DONE $(date)"

#!/usr/bin/env bash
# Kompilieren wie run_verify.sh (gcc -O3 -march=native nach /tmp). Logs: WORKDIR/verify.tsv
# Ersatz-Pilot: CA(1294336; 5, 18, 16) pruefen. Aus der Repo-Wurzel:
#   scripts/p8pilot/run_verify_lin316.sh WORKDIR vi "0 2 4"   -> verify_independent POS, Teile s von S=6
#   scripts/p8pilot/run_verify_lin316.sh WORKDIR rest         -> ca_verify POS/NEG, zaehler POS/NEG, verify_independent NEG Teil 0 von 8
W=$1; MODE=$2; R=$(pwd); F=CA_1294336_5_18_16.txt; N=1294336; K=18; T=5; V=16
run() { local tag=$1; shift; local st=$(date -u +%FT%TZ); local t0=$(date +%s.%N)
  "$@" > $W/$tag.log 2>&1; local e=$?; local t1=$(date +%s.%N)
  printf '%s\t%s\t%s\t%.1f\n' "$tag" "$e" "$st" "$(echo "$t1-$t0"|bc)" >> $W/verify.tsv; }
if [ "$MODE" = vi ]; then
  for s in $3; do run vi_pos_${s}of6 python3 $R/scripts/p8pilot/vi_shard.py $W/$F $T $V $N $K $s 6; done
else
  [ -f $W/NEG_$F ] || head -n $((N-1)) $W/$F > $W/NEG_$F
  run cav_pos /tmp/ca_verify $W/$F $T $V 2
  run cav_neg /tmp/ca_verify $W/NEG_$F $T $V 2
  run zae_pos /tmp/zaehler $W/$F $T $V $N $K
  run zae_neg /tmp/zaehler $W/NEG_$F $T $V $((N-1)) $K
  run vi_neg_0of8 python3 $R/scripts/p8pilot/vi_shard.py $W/NEG_$F $T $V $((N-1)) $K 0 8
fi

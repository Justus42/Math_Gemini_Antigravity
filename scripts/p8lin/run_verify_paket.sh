#!/usr/bin/env bash
# LIN-2D-Paket: sieben Arrays mit ca_verify, verify_independent.py und zaehler.c pruefen, je POS/NEG.
# Aus der Repo-Wurzel: scripts/p8lin/run_verify_paket.sh WORKDIR   (ca_verify, zaehler vorher nach /tmp kompiliert)
W=$1; R=$(pwd)
run() { local tag=$1; shift; local st=$(date -u +%FT%TZ); local t0=$(date +%s.%N)
  "$@" > $W/$tag.log 2>&1; local e=$?; local t1=$(date +%s.%N)
  printf '%s\t%s\t%s\t%.1f\n' "$tag" "$e" "$st" "$(echo "$t1-$t0"|bc)" >> $W/verify.tsv; }
for f in $(ls $W/CA_*.txt | xargs -n1 basename | sort -t_ -k2,2n); do
  IFS=_ read -r _ N T K V <<< "${f%.txt}"; b=${f%.txt}
  head -n $((N-1)) $W/$f > $W/NEG_$f
  run ${b}_cav_pos /tmp/ca_verify $W/$f $T $V 2
  run ${b}_cav_neg /tmp/ca_verify $W/NEG_$f $T $V 2
  run ${b}_zae_pos /tmp/zaehler $W/$f $T $V $N $K
  run ${b}_zae_neg /tmp/zaehler $W/NEG_$f $T $V $((N-1)) $K
  if [ "$N" -lt 400000 ]; then
    run ${b}_vi_pos python3 $R/verifiers/verify_independent.py $W/$f $T $V --expected-n $N --expected-k $K
    run ${b}_vi_neg python3 $R/verifiers/verify_independent.py $W/NEG_$f $T $V --expected-n $((N-1)) --expected-k $K
  else   # grosse Dateien: verify_independent in zwei parallelen Teilen, NEG auf einem Achtel
    run ${b}_vi_pos_0of2 python3 $R/scripts/p8pilot/vi_shard.py $W/$f $T $V $N $K 0 2 &
    run ${b}_vi_pos_1of2 python3 $R/scripts/p8pilot/vi_shard.py $W/$f $T $V $N $K 1 2; wait
    run ${b}_vi_neg_0of8 python3 $R/scripts/p8pilot/vi_shard.py $W/NEG_$f $T $V $((N-1)) $K 0 8
  fi
done
echo FERTIG >> $W/verify.tsv

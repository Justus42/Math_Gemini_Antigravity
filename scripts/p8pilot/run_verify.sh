#!/usr/bin/env bash
# P8-PILOT: CA(1359872; 5, 18, 16) mit ca_verify, verify_independent.py und zaehler.c pruefen,
# je POS (Array) und NEG (letzte Zeile gestrichen, N-1). Aus dem Repo-Wurzelverzeichnis:
#   gcc -O3 -march=native -pthread -o /tmp/ca_verify verifiers/ca_verify.c -lm
#   gcc -O3 -march=native -o /tmp/zaehler scripts/pruefer/zaehler.c
#   scripts/p8pilot/run_verify.sh WORKDIR > WORKDIR/verify.tsv
# verify_independent POS laeuft parallel zu den uebrigen Pruefungen (2 vCPU).
W=$1; R=$(pwd); F=CA_1359872_5_18_16.txt; N=1359872; K=18; T=5; V=16
head -n $((N-1)) $W/$F > $W/NEG_$F
run() { local tag=$1; shift; local st=$(date -u +%FT%TZ); local t0=$(date +%s.%N)
  "$@" > $W/$tag.log 2>&1; local e=$?; local t1=$(date +%s.%N)
  printf '%s\t%s\t%s\t%.1f\n' "$tag" "$e" "$st" "$(echo "$t1-$t0"|bc)"; }
run vi_pos python3 $R/verifiers/verify_independent.py $W/$F $T $V --expected-n $N --expected-k $K > $W/vi_pos.tsv &
run cav_pos /tmp/ca_verify $W/$F $T $V 2
run cav_neg /tmp/ca_verify $W/NEG_$F $T $V 2
run zae_pos /tmp/zaehler $W/$F $T $V $N $K
run zae_neg /tmp/zaehler $W/NEG_$F $T $V $((N-1)) $K
run vi_neg python3 $R/verifiers/verify_independent.py $W/NEG_$F $T $V --expected-n $((N-1)) --expected-k $K
wait; cat $W/vi_pos.tsv

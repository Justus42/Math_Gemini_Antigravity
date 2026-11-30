#!/usr/bin/env bash
# P8-KORR: verify_independent.py auf jede Datei der Liste. Aus dem Repo-Wurzelverzeichnis:
#   scripts/p8korr/run_verify_independent.sh WORKDIR LISTE > vi.tsv
V=$(pwd)/verifiers; W=$1
while read -r f; do b=${f%.txt}; IFS=_ read -r _ n t k v <<<"$b"; st=$(date -u +%FT%TZ); t0=$(date +%s.%N); python3 $V/verify_independent.py --expected-n $n --expected-k $k $W/$f $t $v > $W/$b.verify_independent.log 2>&1; e=$?; t1=$(date +%s.%N); printf '%s\tverify_independent\t%s\t%s\t%.2f\n' $f $e $st $(echo "$t1-$t0"|bc); done < "$2"

#!/usr/bin/env bash
# P8-KORR: ca_verify (2 Threads) auf jede Datei der Liste. Aus dem Repo-Wurzelverzeichnis:
#   gcc -O3 -march=native -pthread -o verifiers/ca_verify verifiers/ca_verify.c -lm
#   scripts/p8korr/run_ca_verify.sh WORKDIR LISTE > cav.tsv
# Ausgabe: datei, verifier, exit, start_utc, sekunden; Log je Datei unter WORKDIR/<name>.ca_verify.log
V=$(pwd)/verifiers; W=$1
while read -r f; do b=${f%.txt}; IFS=_ read -r _ n t k v <<<"$b"; st=$(date -u +%FT%TZ); t0=$(date +%s.%N); $V/ca_verify $W/$f $t $v 2 > $W/$b.ca_verify.log 2>&1; e=$?; t1=$(date +%s.%N); printf '%s\tca_verify\t%s\t%s\t%.2f\n' $f $e $st $(echo "$t1-$t0"|bc); done < "$2"

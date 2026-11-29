#!/bin/bash
# usage: run_case.sh <workdir> <name>
# Solves <workdir>/<name>.cnf with CaDiCaL (DRAT proof), checks the proof with drat-trim, appends one line to
# <workdir>/RESULTS.txt. Paths of the two programs via the environment variables CAD and DT.
: "${CAD:?set CAD to the cadical binary}"; : "${DT:?set DT to the drat-trim binary}"
w=$1; n=$2; S=$(date +%s.%N)
"$CAD" -q "$w/$n.cnf" "$w/$n.drat" > "$w/$n.out" 2>&1; rc=$?
M=$(date +%s.%N); v=NA
if [ $rc -eq 20 ]; then
  "$DT" "$w/$n.cnf" "$w/$n.drat" -t 3600 > "$w/$n.dt" 2>&1
  # drat-trim writes progress lines that end in a carriage return
  if tr '\r' '\n' < "$w/$n.dt" | grep -q '^s VERIFIED$'; then v=1; else v=0; fi
fi
E=$(date +%s.%N)
echo "$n cadical_rc=$rc solve_s=$(echo "$M - $S" | bc | cut -c1-7) drat_bytes=$(stat -c %s "$w/$n.drat") drat_sha256=$(sha256sum "$w/$n.drat" | cut -c1-64) drattrim_verified=$v check_s=$(echo "$E - $M" | bc | cut -c1-7)" >> "$w/RESULTS.txt"

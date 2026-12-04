#!/bin/bash
# Fallweise SAT-Laeufe q=5,k=7 (Fall = festes Wort, das O0 deckt), hierarchische Kodierung,
# jeder UNSAT-Fall sofort mit drat-trim geprueft. Arbeiter WI von WN.
# Aufruf: r1d_run_cases.sh <cadical> <drat-trim> <arbeitsverz> <WI> <WN> <timeout_s>
CAD=$1; DT=$2; W=$3; WI=$4; WN=$5; TO=$6; R=$(dirname "$(readlink -f "$0")")
cd "$W"; i=0
for c in $(python3 "$R/r1d_cases.py"); do
  if [ $((i % WN)) -eq "$WI" ]; then
    python3 "$R/r1d_sat_encode_hier.py" 5 7 "case_$c.cnf" --fix "$c" 2>/dev/null
    s=$(date +%s.%N); "$CAD" -q --seed=1 -t "$TO" "case_$c.cnf" "case_$c.drat" > "case_$c.out"; rc=$?; e=$(date +%s.%N)
    line="$c cadical_rc=$rc t_solve=$(echo "$e - $s" | bc)"
    if [ $rc -eq 20 ]; then
      s=$(date +%s.%N); "$DT" "case_$c.cnf" "case_$c.drat" -t 20000 > "case_$c.dt"; drc=$?; e=$(date +%s.%N)
      line="$line drat_rc=$drc drat=$(grep -E '^s ' case_$c.dt | tr ' ' '_') t_drat=$(echo "$e - $s" | bc) sha_cnf=$(sha256sum case_$c.cnf | cut -c1-64) sha_drat=$(sha256sum case_$c.drat | cut -c1-64) drat_bytes=$(stat -c %s case_$c.drat)"
      rm -f "case_$c.drat"
    else rm -f "case_$c.drat"; fi
    rm -f "case_$c.cnf"
    echo "$line" >> "cases_w$WI.log"
  fi
  i=$((i+1))
done
echo DONE >> "cases_w$WI.log"

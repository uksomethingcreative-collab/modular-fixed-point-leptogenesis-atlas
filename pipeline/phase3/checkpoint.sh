#!/bin/bash
# Phase 3 checkpointer: commits + pushes results/phase3/ and pipeline/phase3/ whenever >= 3 new rows have finished or
# ~45 min have passed (if anything changed). Exits after a final checkpoint once the run log says ALL DONE.
#   nohup setsid bash pipeline/phase3/checkpoint.sh > /tmp/phase3/checkpoint.log 2>&1 < /dev/null &
REPO=/home/claude/modular-fixed-point-leptogenesis-atlas
LOG=${PHASE3_LOG:-/tmp/phase3/run.log}
NROWS=54
cd "$REPO" || exit 1
last_rows=$(ls results/phase3/R*.json 2>/dev/null | wc -l)
last_t=$(date +%s)
checkpoint() {
  n=$(ls results/phase3/R*.json 2>/dev/null | wc -l)
  git add results/phase3 pipeline/phase3
  if git diff --cached --quiet; then echo "$(date -u +%FT%TZ) nothing to commit"; return; fi
  git -c user.name="Josh Butler" -c user.email="uksomethingcreative-collab@users.noreply.github.com" \
      commit -q -m "phase 3 checkpoint: $n/$NROWS rows" -- results/phase3 pipeline/phase3
  git -c push.negotiate=true push -q origin HEAD 2>&1 | tail -3
  echo "$(date -u +%FT%TZ) checkpoint $n/$NROWS rows ($(git log -1 --format=%h))"
  last_rows=$n; last_t=$(date +%s)
}
while true; do
  n=$(ls results/phase3/R*.json 2>/dev/null | wc -l)
  now=$(date +%s)
  if grep -q "ALL DONE" "$LOG" 2>/dev/null; then checkpoint; echo done; exit 0; fi
  if [ $((n - last_rows)) -ge 3 ] || [ $((now - last_t)) -ge 2700 ]; then checkpoint; last_t=$now; fi
  sleep 120
done

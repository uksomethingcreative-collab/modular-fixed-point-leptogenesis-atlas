#!/bin/bash
# Phase 2 checkpointer: copies the column cache from /tmp/phase2/cache (first launch) into results/phase2/cache, and
# commits + pushes results/phase2/ and pipeline/phase2/ whenever >= 3 new rows have finished or ~45 min have passed
# (if anything changed). Exits after a final checkpoint once the run log says ALL DONE.
#   nohup setsid bash pipeline/phase2/checkpoint.sh > /tmp/phase2/checkpoint.log 2>&1 < /dev/null &
REPO=/home/claude/modular-fixed-point-leptogenesis-atlas
LOG=${PHASE2_LOG:-/tmp/phase2/run.log}
cd "$REPO" || exit 1
last_rows=$(ls results/phase2/R*.json 2>/dev/null | wc -l)
last_t=0
checkpoint() {
  n=$(ls results/phase2/R*.json 2>/dev/null | wc -l)
  git add results/phase2 pipeline/phase2
  if git diff --cached --quiet; then echo "$(date -u +%FT%TZ) nothing to commit"; return; fi
  git -c user.name="Josh Butler" -c user.email="uksomethingcreative-collab@users.noreply.github.com" \
      commit -q -m "phase 2 checkpoint: $n/60 rows" -- results/phase2 pipeline/phase2
  git -c push.negotiate=true push -q origin HEAD 2>&1 | tail -3
  echo "$(date -u +%FT%TZ) checkpoint $n/60 rows ($(git log -1 --format=%h))"
  last_rows=$n; last_t=$(date +%s)
}
while true; do
  if [ -d /tmp/phase2/cache ]; then
    mkdir -p results/phase2/cache
    for d in /tmp/phase2/cache/*/; do
      [ -d "$d" ] || continue
      r=$(basename "$d"); mkdir -p "results/phase2/cache/$r"
      for f in "$d"*.json; do [ -e "$f" ] && [ ! -e "results/phase2/cache/$r/$(basename "$f")" ] && cp "$f" "results/phase2/cache/$r/"; done
    done
  fi
  n=$(ls results/phase2/R*.json 2>/dev/null | wc -l)
  now=$(date +%s)
  if grep -q "ALL DONE" "$LOG" 2>/dev/null; then checkpoint; echo done; exit 0; fi
  if [ $((n - last_rows)) -ge 3 ] || [ $((now - last_t)) -ge 2700 ]; then checkpoint; last_t=$now; fi
  sleep 300
done

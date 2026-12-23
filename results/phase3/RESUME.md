# Phase 3: how to resume after a restart

**What is saved, and where**
- Finished rows: `results/phase3/<row>.json`. A row whose JSON exists is skipped on relaunch.
- Finished (row, ordering) units: `results/phase3/units/<row>__<ordering>.json`, read back instead of recomputed.
- Every solve: one JSON line in `results/phase3/cache/<row>/solves_<pid>.jsonl` (key: tan beta, log10 ratio,
  log10 M1, z_RH). On relaunch all lines are read back (a truncated last line is ignored), so a unit that was
  interrupted replays its finished solves from the cache and recomputes only the solve that was running.
- Checkpoints: `pipeline/phase3/checkpoint.sh` commits and pushes `results/phase3/` and `pipeline/phase3/` (message
  "phase 3 checkpoint: N/54 rows") after every 3 new rows and at least every ~45 minutes.

**Relaunch** (after `git pull` if the container is new):

```bash
cd /home/claude/modular-fixed-point-leptogenesis-atlas
pip install --break-system-packages -q numba termcolor mpmath tqdm multiprocess python-dateutil mpltern   # new container only
mkdir -p /tmp/phase3
pgrep -f run_phase3.py && echo "already running" || \
  nohup setsid python3 pipeline/phase3/run_phase3.py --workers 2 >> /tmp/phase3/run.log 2>&1 < /dev/null &
pgrep -f phase3/checkpoint.sh || nohup setsid bash pipeline/phase3/checkpoint.sh >> /tmp/phase3/checkpoint.log 2>&1 < /dev/null &
```

ULYSSES 3.0.2 and progressbar 2.5 must be unpacked as described in `results/phase2/RESUME.md` (the runner imports
the phase-2 modules, which add them to sys.path).

When `ALL DONE` appears in `/tmp/phase3/run.log`:

```bash
python3 pipeline/phase3/summarize.py      # writes results/phase3/SUMMARY.md
```

then commit and push (the checkpointer makes a final commit when it sees ALL DONE; run it again by hand after the
summary, or commit `results/phase3` directly).

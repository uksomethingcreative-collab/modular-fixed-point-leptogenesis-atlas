# Phase 4: how to resume after a restart

**What is saved, and where**
- Finished rows: `results/phase4/<row>.json`. A row whose JSON exists is skipped on relaunch.
- Finished (row, label setting) units: `results/phase4/units/<row>__<tag>.json`, read back instead of recomputed.
- Every solve: one JSON line in `results/phase4/cache/<row>/solves_<pid>.jsonl` (key: tag, tan beta, log10 ratio,
  log10 M1, z). On relaunch all lines are read back (a truncated last line is ignored), so an interrupted unit replays
  its finished solves and recomputes only the solve that was running. Primary-setting values come read-only from
  `results/phase2/` and `results/phase3/cache/`.
- Checkpoints: `pipeline/phase4/checkpoint.sh` commits and pushes **only** `results/phase4/` and `pipeline/phase4/`
  ("phase 4 checkpoint: N/54 rows") after every 3 new rows and at least every ~45 minutes.

**Relaunch** (after `git pull` if the container is new):

```bash
cd /home/claude/modular-fixed-point-leptogenesis-atlas
pip install --break-system-packages -q numba termcolor mpmath tqdm multiprocess python-dateutil mpltern   # new container only
mkdir -p /tmp/phase4
pgrep -f run_phase4.py && echo "already running" || \
  nohup setsid python3 pipeline/phase4/run_phase4.py --workers 2 >> /tmp/phase4/run.log 2>&1 < /dev/null &
pgrep -f phase4/checkpoint.sh || nohup setsid bash pipeline/phase4/checkpoint.sh >> /tmp/phase4/checkpoint.log 2>&1 < /dev/null &
```

Needs: ULYSSES 3.0.2 and progressbar 2.5 unpacked as in `results/phase2/RESUME.md` (the runner imports the phase-2/3
modules, which add them to sys.path), and the A5 repository at `/home/claude/a5new` (for `susy/susy_uls.py` and
`code/uls_fix.py`, the Boltzmann cross-check).

When `ALL DONE` appears in `/tmp/phase4/run.log`:

```bash
python3 pipeline/phase4/summarize.py      # writes results/phase4/SUMMARY.md
```

then commit and push `results/phase4` and `pipeline/phase4` (the checkpointer makes a final commit when it sees
ALL DONE; commit again by hand after the summary).

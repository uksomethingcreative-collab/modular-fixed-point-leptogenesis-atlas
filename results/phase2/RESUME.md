# Phase 2: how to resume after a restart

**What is saved, and where**
- Finished rows: `results/phase2/<row>.json`. A row whose JSON exists is skipped on relaunch.
- Finished ratio columns (every M1 point of one ratio value of one row): `results/phase2/cache/<row>/<log10 ratio>.json`.
  On relaunch a cached column is read back instead of being recomputed. The first launch wrote these to
  `/tmp/phase2/cache/`; the checkpointer copies them into `results/phase2/cache/`, and the runner reads both places.
- Checkpoints: `pipeline/phase2/checkpoint.sh` commits and pushes `results/phase2/` and `pipeline/phase2/` (message
  "phase 2 checkpoint: N/60 rows") after every 3 new rows and at least every ~45 minutes.
- At most the columns that were still running are lost: up to 3 columns, about 25 points each, roughly 2-4 minutes
  of compute per column.

**Relaunch** (from any directory, after `git pull` if the container is new):

```bash
cd /home/claude/modular-fixed-point-leptogenesis-atlas
pip install --break-system-packages -q numba termcolor mpmath tqdm multiprocess python-dateutil mpltern   # new container only
mkdir -p /tmp/phase2
# do not start a second copy while one is running:
pgrep -f run_phase2.py && echo "already running" || \
  nohup setsid python3 pipeline/phase2/run_phase2.py --workers 2 > /tmp/phase2/run.log 2>&1 < /dev/null &
pgrep -f checkpoint.sh || nohup setsid bash pipeline/phase2/checkpoint.sh > /tmp/phase2/checkpoint.log 2>&1 < /dev/null &
```

ULYSSES 3.0.2 has to be at
`/root/claude-science-work/claude-042486f3/.cache/src/ulysses-3.0.2-unpacked/ulysses-3.0.2`, and progressbar 2.5 has to be
at the matching `progressbar-2.5-unpacked/progressbar-2.5`. The runner adds both to sys.path itself. If a new container
lacks them, unpack the PyPI sdists `ulysses-3.0.2.tar.gz` and `progressbar-2.5.tar.gz` there.

**Resume behaviour.** The runner prints `rows to do: k of 60`. It queues the unfinished rows' columns in PLAN order
(G7 X-XIV, G1, G3, G5, G9, G8, then G7 I-IX), takes cached columns straight from disk, and recomputes only the
missing ones. If a row's coarse columns are all there, it works out the sign-change refinement again, which is
deterministic, and computes any refinement column that is not yet cached. Results are identical to an
uninterrupted run (the solver is deterministic, gate 1). Progress is in `/tmp/phase2/run.log`, one line per
finished row. When `ALL DONE` appears:

```bash
python3 pipeline/phase2/summarize.py      # writes results/phase2/SUMMARY.md
```

The checkpointer then makes its final commit and push, and exits.

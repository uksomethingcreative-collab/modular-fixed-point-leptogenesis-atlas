"""Run fit.run_row for the given rows, one JSON per row in /tmp/fitter/rows/ (for parallel workers).

    python3 pipeline/fit/run_rows.py R15 R16 ...
Then pipeline/fit/write_outputs.py merges them into models/fit.json and models/FIT.md.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit  # noqa: E402

OUT = '/tmp/fitter/rows'
os.makedirs(OUT, exist_ok=True)
for rid in sys.argv[1:]:
    if os.path.exists(os.path.join(OUT, rid + '.json')):
        continue
    r = fit.clean(fit.run_row(rid))
    json.dump(r, open(os.path.join(OUT, rid + '.json'), 'w'))
    print(rid, 'done %.0fs' % r['seconds'], flush=True)

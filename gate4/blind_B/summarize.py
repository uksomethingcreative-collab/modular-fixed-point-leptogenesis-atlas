"""Summary table of shard B results (printed; used for REPORT.md)."""
import json, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for fn in sorted(glob.glob(os.path.join(HERE, "results", "*.json"))):
    d = json.load(open(fn)); a = d["admission"]; p = a["passing"][0] if a["passing"] else {}
    conv = f"P={p.get('P')} Ul{'*' if p.get('Ul_conj') else ''} conj={p.get('conj')}" if p else "-"
    line = f"| {d['case']} | {a['outcome']} | {conv} | {p.get('worst', float('nan')):.2f} | {d.get('tree_cp',{}).get('status','-')} |"
    for o in ("M_atm < M_sol", "M_sol < M_atm"):
        v = d.get("lepto", {}).get("orderings", {}).get(o)
        if v is None: line += " - |"; continue
        sc = [pt for pt in v["points"] if pt.get("signchange_first_success") is not None]
        extra = f" (sign-change bracket at {len(sc)} ratio pts)" if sc else ""
        line += (f" yes, {v['min_lgM1']:.2f} (x=10^{v['at_lgx']}){' edge' if v.get('at_edge') else ''}{extra} |"
                 if v["success"] else f" no{extra} |")
    rows.append(line)
print("| case | admission | passing element | worst dev/tol | tree CP | M_atm<M_sol: log10 M1,min | M_sol<M_atm: log10 M1,min |")
print("|---|---|---|---|---|---|---|")
print("\n".join(rows))

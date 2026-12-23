import json,glob,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../results')
order=['N%d'%i for i in range(1,22)]+['I%d'%i for i in [1,2,3,4,5,6,7,8,9,11,12,13,14]]
rows=[]
for n in order:
    fn=f'{R}/2607.07865_{n}.json'
    if not os.path.exists(fn): rows.append(f'| {n} | (not run) |||||'); continue
    d=json.load(open(fn)); ce=d.get('chosen_element',{})
    el=f"P{ce.get('P')}, U_l{'*' if ce.get('Ul_conj') else ''}, conj={ce.get('conj')}" if ce else '-'
    o=d.get('orderings',{})
    def f(k):
        x=o.get(k); 
        if not x: return '-'
        if not x['success']: return 'fail'
        return ('<=8' if x.get('edge') else '%.2f'%x['minlogM1'])+' (log x=%.2f)'%x['at_log_ratio']
    rows.append(f"| {n} | {d['admission']} ({len(d['passing_elements'])} elem.; {d['n_physically_distinct_passing']} distinct) | {el} | {', '.join(d['admission_dropped_A7']) or '-'} | {d.get('cp',{}).get('status','-')} | {f('M_atm < M_sol')} | {f('M_sol < M_atm')} |")
print('| case | admission | passing element | A7 dropped | tree CP | M_atm<M_sol: min log10 M1 | M_sol<M_atm: min log10 M1 |\n|---|---|---|---|---|---|---|')
print('\n'.join(rows))

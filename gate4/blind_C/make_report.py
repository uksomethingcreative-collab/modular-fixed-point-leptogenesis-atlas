import json, glob, os
order = ['2211.00654_CSD(1+sqrt6)_SK', '2211.00654_CSD(1-sqrt6)_SK', '2304.05958_CSD(1-sqrt6)_noSK', '2312.09010_natural',
         '2211.00654_CSD(1-sqrt6)_noSK', '2312.09010_unrestricted', '2103.16311_localmin1', '2103.16311_localmin2', '1910.03460_B',
         '2309.15901_CSD(1+sqrt6)', '2309.15901_CSD(1-sqrt6)', '1910.03460_S4_W6', '1910.03460_S4_3RHN', '1910.03460_A4_2RHN', '1910.03460_A4_3RHN']
rows = []
for k in order:
    fn = f'results/{k}.json'
    if not os.path.exists(fn): rows.append(f'| {k} | (missing) | | | |'); continue
    d = json.load(open(fn))
    adm = d['admission'] + (f" ({d['element']})" if d.get('element') else '')
    tc = d.get('tree_CP', '-')
    ords = []
    if d.get('orderings'):
        for on, r in d['orderings'].items():
            if r['success']:
                ords.append(f"{on}: success, min log10 M1 = {r['min_log10M1']:.2f}" + (f" ({r['edge']})" if r.get('edge') else ''))
            else:
                ords.append(f"{on}: fail")
    elif d['admission'] == 'Admitted' and not d.get('leptogenesis_done'):
        ords.append('RUN NOT FINISHED')
    else:
        ords.append('not run')
    lab = '' if d.get('susy') is None else ('MSSM DME, tan b = %s' % d['tanb'] if d['susy'] else 'SM proxy (3DME)')
    rows.append(f"| {k} | {adm} | {tc} | {lab} | {'<br>'.join(ords)} |")
print('\n'.join(rows))

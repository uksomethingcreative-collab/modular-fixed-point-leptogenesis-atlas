import numpy as np
from adm_csd import run
from models import s6
U = {'ma': 0.01, 'bpi': 0.01, 'mb': 0.01}
Q = {'t12': (34.34, 0.01), 't23': (48.31, 0.01), 't13': (8.54, 0.01), 'delta': (284, 1), 'dm21': (74.2, 0.1), 'dm31': (2510, 1)}
run('2304 CSD(1-s6) noSK', 1 - s6, None, 1.24, 2.28, Q, ma=31.47, units=U)
Q2 = {'t12': (34.30, 0.01), 't23': (46.98, 0.01), 't13': (8.75, 0.01), 'delta': (278, 1), 'dm21': (71.3, 0.1), 'dm31': (2520, 1)}
run('2304 CSD(1-s6) SK [not mine]', 1 - s6, None, 1.26, 2.32, Q2, ma=30.50, units=U)
run('2312 natural (Me diagonal)', 1 + s6, None, 1.24, 2.32, Q, ma=31.47, units=U, flipped=True)
run('2312 natural with mb=2.28 [diagnostic]', 1 + s6, None, 1.24, 2.28, Q, ma=31.47, units=U, flipped=True)

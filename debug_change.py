import sys
sys.path.insert(0, 'src')
from src.tools.rules import BY_ID

for rid in ['sonorisation', 'b_w_spirant', 'palat_ka', 'syncope_pen', 'amuis_fin', 'syncope_pret']:
    rule = BY_ID[rid]
    print(f'{rid}: {rule["change"]}')

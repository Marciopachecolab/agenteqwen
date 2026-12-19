import sys
sys.path.insert(0, 'src')
from src.tools.conditions import can_change, check_conditions

tests = [
    ('sonorisation', '[rípa]'),
    ('sonorisation', '[kantā́rē]'),
    ('b_w_spirant', '[bŏnĭtā́tĕ]'),
    ('b_w_spirant', '[kláwŭ]'),
    ('palat_ka', '[kantā́rē]'),
    ('palat_ka', '[ámika]'),
    ('syncope_pen', '[ánĭma]'),
    ('syncope_pret', '[bŏnĭtā́tĕ]'),
    ('amuis_fin', '[ønœ̣́r]'),
    ('amuis_fin', '[kantā́rē]'),
    ('syncope_pret', '[bŏnĭtā́tĕ]'),
    ('amuis_fin', '[ønœ̣́r]'),
]

print('=== can_change tests ===')
for rid, form in tests:
    result = can_change(rid, form)
    print('{:20s} {:20s} -> {}'.format(rid, form, result))

print()
print('=== check_conditions tests ===')
for rid, form in tests:
    result = check_conditions(rid, form)
    print('{:20s} {:20s} -> {:10s} {}'.format(rid, form, result['status'], result['reasons']))

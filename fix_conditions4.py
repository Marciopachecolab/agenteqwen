with open('src/tools/conditions.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the end of the check_conditions function (the actual function, not the test code)
# The real check_conditions function should end before the test cases
# Find the last occurrence of "def check_conditions"
import re
matches = list(re.finditer(r'^def check_conditions\(rule_id: str, form: str\) -> dict:', content, re.MULTILINE))
if len(matches) >= 2:
    # The second one is the test code inside the function
    last_def = matches[-1].start()
    # Find the end of the function (next def or if __name__ or end of file)
    next_def = content.find('\ndef ', matches[0].start() + 1)
    if next_def == -1:
        next_def = content.find('\nif __name__ == "__main__":')
    if next_def == -1:
        next_def = len(content)
    actual_end = next_def
    print('Actual function ends at:', actual_end)
    
    # The test code starts after the actual function
    test_start = content.find('test_cases = [', actual_end)
    if test_start == -1:
        print('Could not find test_cases')
    else:
        # Replace from test_start to end
        new_end = '''if __name__ == "__main__":
    import sys, json
    test_cases = [
        ("sonorisation", "[rípa]"),
        ("sonorisation", "[kantā́rē]"),
        ("b_w_spirant", "[bŏnĭtā́tĕ]"),
        ("b_w_spirant", "[kláwŭ]"),
        ("palat_ka", "[kantā́rē]"),
        ("palat_ka", "[ámika]"),
        ("g_a_y", "[amíga]"),
        ("g_a_y", "[amíga]"),  # a,e,i + a
        ("g_ou_amuis", "[d͜žogátŭ]"),
        ("bartsch_1", "[bayz̮áre]"),
        ("a_init_palat", "[tšavállos]"),
        ("diph_cond_e", "[mę́yyŭ]"),
        ("syncope_pen", "[ánĭma]"),
        ("syncope_pret", "[bŏnĭtā́tĕ]"),
        ("yod_transition", "[bays̮áre]"),
        ("vocal_l", "[áłba]"),
        ("amuis_fin", "[ønœ̣́r]"),
        ("loi_position", "[ǫnœ̣́r]"),
    ]
    for rid, form in test_cases:
        res = check_conditions(rid, form)
        print(f"{rid:20s} {form:20s} -> {res['status']:10s} {res['reasons']}")

if __name__ == "__main__":
    pass
'''
        
        # Find where the test cases start
        test_idx = content.rindex('test_cases = [')
        # Replace from test_idx to end
        new_content = content[:test_idx] + new_content[content.index('if __name__ == "__main__":'):]
        # Actually, let's just replace from the second def check_conditions
        
print("Need to rewrite the whole file properly")

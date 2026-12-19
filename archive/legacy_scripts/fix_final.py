import re

with open('src/tools/conditions.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all check_conditions definitions
matches = list(re.finditer(r'^def check_conditions\(rule_id: str, form: str\) -> dict:', content, re.MULTILINE))
print(f'Found {len(matches)} check_conditions definitions')

if len(matches) >= 2:
    first_def = matches[0].start()
    second_def = matches[1].start()
    print(f'First def at: {first_def}')
    print(f'Second def at: {second_def}')
    
    # The real function is the first one, ends before the second
    real_func_end = second_def
    
    # Find the end of the first function (before the second def)
    # Find the last return in the first function
    content_before_second = content[:second_def]
    last_return = content_before_second.rindex('return {"status": overall, "reasons": reasons}')
    line_end = content_before_second.index('\n', last_return) + 1
    
    # Rebuild the file: keep everything up to the end of the first function
    # Then add the test code properly
    new_content = content[:line_end + 1] + '''

if __name__ == "__main__":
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
    
    with open('src/tools/conditions.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print('SUCCESS')
else:
    print('Could not find two check_conditions definitions')
    # Fallback: just remove everything after the first function ends
    first_def = matches[0].start()
    # Find the end of the first function
    content_after = content[first_def:]
    # Find the last return
    last_return = content_after.rindex('return {"status": overall, "reasons": reasons}')
    line_end = content_after.index('\n', last_return) + 1
    new_content = content[:first_def + line_end + 1] + '''
if __name__ == "__main__":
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
    with open('src/tools/conditions.py', 'w', encoding='utf-8') as f:
        f.write(content[:first_def + line_end + 1] + new_content)
    print('SUCCESS (fallback)')

with open('src/tools/conditions.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the start of the check_conditions function (the real one, not the recursive one)
import re
matches = list(re.finditer(r'^def check_conditions\(rule_id: str, form: str\) -> dict:', content, re.MULTILINE))
if len(matches) >= 2:
    # The first one is the real function
    first_def = matches[0].start()
    second_def = matches[1].start()
    print(f'First def at: {first_def}')
    print(f'Second def at: {second_def}')
    
    # The real function ends before the second def
    real_func_end = second_def
    
    # Find the end of the first function (before the second def)
    # We need to find where the first function ends
    # It should be before the second def
    content_before_second = content[:second_def]
    
    # Find the last return statement in the first function
    last_return = content_before_second.rindex('return {"status": overall, "reasons": reasons}')
    # Find the end of that line
    line_end = content_before_second.index('\n', last_return) + 1
    
    # Now we have the correct end of the real function
    real_content = content[:line_end + 1]
    
    # Now add the test code after the function
    new_content = real_content + '''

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
except Exception as e:
    print('ERROR:', e)
    import traceback
    traceback.print_exc()

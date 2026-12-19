with open('src/tools/conditions.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the test cases section and fix it
# Find the last occurrence of the test cases
idx = content.rindex('test_cases = [')
# Find the end of the file
# Replace from the test_cases to the end
old = content[idx:]
print('OLD LEN:', len(old))
print('OLD:', repr(old[:200]))

new = '''test_cases = [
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

if old in content:
    content = content[:content.rindex(old)] + new
    with open('src/tools/conditions.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('SUCCESS')
else:
    print('OLD NOT FOUND')

with open('src/tools/conditions.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the start of can_change function
start = content.index('def can_change(rule_id: str, form: str) -> bool:')
# Find the test cases section
test_start = content.index('if __name__ == "__main__":') if 'if __name__ == "__main__":' in content else content.index('test_cases = [')
# Actually, let's find the end of can_change function
# Find the next function definition after can_change
import re
# Find the end of can_change function (next def or if __name__)
matches = list(re.finditer(r'^def |\nif __name__ == "__main__":', content[start:], re.MULTILINE))
if len(matches) >= 2:
    end = start + matches[1].start()
else:
    end = len(content)

old = content[start:end]
print('OLD LENGTH:', len(old))

new = '''def can_change(rule_id: str, form: str) -> bool:
    """Quick pre-filter: can this rule potentially apply to this form?
    
    Conservative: returns True if the rule MIGHT apply (i.e., its left-hand side
    pattern could match the form), False only if we're CERTAIN it cannot apply.
    """
    if rule_id not in BY_ID:
        return False
    rule = BY_ID[rule_id]
    change = rule.get("change", "")
    if not change:
        return False
    
    patterns = _parse_change_left(change)
    if not patterns:
        return True  # Unknown pattern, be conservative
    
    form_sounds = _sounds_in_form(form)
    
    # Check if any pattern could match
    for pattern in patterns:
        if pattern in ("V", "C"):
            # Generic vowel/consonant - likely present
            return True
        if pattern in _sounds_in_form(form):
            return True
    return False


def check_conditions(rule_id: str, form: str) -> dict:
    """Interface principal.

    Retorna:
        {"status": "ok|violated|unknown", "reasons": [str]}
    """
    if rule_id not in BY_ID:
        return {"status": "unknown", "reasons": [f"rule {rule_id} not found"]}

    units = _units(form)

    # 1. Checkers especiais declarados em RULE_CONDITIONS
    required = RULE_CONDITIONS.get(rule_id, [])
    reasons = []
    overall = "ok"

    for pred_name in required:
        checker = SPECIAL_CHECKERS.get(pred_name)
        if checker is None:
            reasons.append(f"{pred_name}: no checker implemented")
            overall = "unknown"
            continue
        try:
            result = checker(rule_id, form, units)
        except Exception as e:
            reasons.append(f"{pred_name}: error {e}")
            overall = "unknown"
            continue

        if result == "violated":
            reasons.append(f"{pred_name}: violated")
            overall = "violated"
        elif result == "unknown":
            reasons.append(f"{pred_name}: unknown")
            if overall == "ok":
                overall = "unknown"
        else:  # "ok"
            reasons.append(f"{pred_name}: ok")

    # 2. Para regras sem configuração, tentar predições genéricas (placeholder)
    if not required:
        return {"status": "unknown", "reasons": ["no condition spec for this rule"]}

    return {"status": overall, "reasons": reasons}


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
'''

if old in content:
    content = content[:start] + new + content[start + len(old):]
    with open('src/tools/conditions.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('SUCCESS')
else:
    print('OLD NOT FOUND')
    print('OLD LEN:', len(old))
    print('OLD START:', repr(old[:100]))
    print('NEW LEN:', len(new))
    print('NEW START:', repr(new[:100]))

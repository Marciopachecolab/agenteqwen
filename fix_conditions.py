with open('src/tools/conditions.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the check_conditions function and replace it
start = content.index('def check_conditions(rule_id: str, form: str) -> dict:')
# Find the next function or end of file
end_marker = 'if __name__ == "__main__":'
end = content.index(end_marker, start)

old = content[start:end]
print('OLD LENGTH:', len(old))

new = '''def check_conditions(rule_id: str, form: str) -> dict:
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
'''

if old in content:
    content = content[:start] + new + content[start + len(old):]
    with open('src/tools/conditions.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('SUCCESS')
else:
    print('OLD NOT FOUND')
    # Debug
    start = content.index('def check_conditions(rule_id: str, form: str) -> dict:')
    old = content[start:start+200]
    print('FOUND:', repr(old[:200]))

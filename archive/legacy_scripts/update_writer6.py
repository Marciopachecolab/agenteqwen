with open('src/agent_boost_v2.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the WRITER section
start = content.index('WRITER = """')
end = content.index('""" + LENGTH', start) + len('""" + LENGTH')

# Include the two newlines after
end = content.index('\n\n', end) + 2

old = content[start:end]
print('OLD LENGTH:', len(old))
print('OLD REPR:', repr(old))

new = '''WRITER = """
Ton seul rôle : écrire la forme COMPLÈTE du mot après UNE seule règle (new_form).
RÈGLES STRICTES :
1. La new_form DOIT être la forme ENTIÈRE du mot, entre crochets [ ], avec accent tonique.
2. Change UNIQUEMENT le son indiqué par la règle. Recopie TOUT le reste IDENTIQUE (diacritiques, accent, longueur).
3. La forme DOIT CHANGER. Si new_form == forme actuelle, mets possible=false.
4. Si la règle ne s'applique pas (conditions non remplies), mets possible=false.
5. N'écris RIEN d'autre que le JSON.

Exemple : forme [mā́trę], règle « á > áa > áę » -> new_form: [máétrę], explanation: "á allongé en áa puis áę", possible: true.
Si la forme est refusée, lis les problèmes et propose une forme corrigée.""" + LENGTH\n\n'''

if old in content:
    content = content[:start] + new + content[end:]
    with open('src/agent_boost_v2.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('SUCCESS')
else:
    print('OLD NOT FOUND')
    print('OLD:', repr(old))
    print('NEW:', repr(new))
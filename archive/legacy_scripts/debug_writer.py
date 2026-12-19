with open('src/agent_boost_v2.py', 'rb') as f:
    c = f.read()
i = c.index(b'WRITER = ')
e = c.index(b'""" + LENGTH', i) + len(b'""" + LENGTH')
print(repr(c[i:e]))
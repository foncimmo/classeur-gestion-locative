# Reconstruit index.html (src/template.html + src/fiches.json) et version.json
import pathlib, re, json
r = pathlib.Path(__file__).parent
t = (r / 'src/template.html').read_text(encoding='utf-8')
f = (r / 'src/fiches.json').read_text(encoding='utf-8').replace('</', '<\\/')
assert '/*FICHES*/' in t
(r / 'index.html').write_text(t.replace('/*FICHES*/', f), encoding='utf-8')
# version = date de la première entrée de MAJ_HIST (même règle que PAGE_V dans la page)
h = t[t.index('const MAJ_HIST='):]
h = h[:h.index('\n')]
m = re.search(r"d:'(\d{4}-\d\d-\d\d)'", h)
v = m.group(1) if m else '2026-12-16'
lm = re.search(r"l:\[(.*?)\]", h)
l = re.findall(r"'((?:[^'\\]|\\.)*)'", lm.group(1)) if (m and lm) else []
(r / 'version.json').write_text(json.dumps({'v': v, 'l': l}, ensure_ascii=False), encoding='utf-8')
print('index.html et version.json reconstruits, version', v)

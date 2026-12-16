# Reconstruit index.html à partir de src/template.html et src/fiches.json
import pathlib
r = pathlib.Path(__file__).parent
t = (r / 'src/template.html').read_text(encoding='utf-8')
f = (r / 'src/fiches.json').read_text(encoding='utf-8').replace('</', '<\\/')
assert '/*FICHES*/' in t
(r / 'index.html').write_text(t.replace('/*FICHES*/', f), encoding='utf-8')
print('index.html reconstruit')

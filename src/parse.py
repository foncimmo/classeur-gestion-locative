import re, json, sys
h = open(sys.argv[1], encoding='utf-8').read()
h = re.sub(r'\?utm_source=chatgpt\.com', '', h)
h = re.sub(r'<colgroup>.*?</colgroup>', '', h, flags=re.S)
h = re.sub(r'<li><p>(.*?)</p></li>', r'<li>\1</li>', h, flags=re.S)
h = re.sub(r'<tr class="(odd|even|header)">', '<tr>', h)
h = re.sub(r'<ol type="1">', '<ol class="steps">', h)
h = re.sub(r'<th><strong>(.*?)</strong></th>', r'<th>\1</th>', h, flags=re.S)
h = h.replace('\n', ' ')
parts = {'J':'Juridique','A':'Assurances','F':'Fiscalité','C':'Charges','I':'Impayés','T':'Travaux','P':'Copropriété','O':'Organisation'}
pat = re.compile(r'<p><strong>FICHE ([A-Z])(\d+) – (.*?)</strong></p>')
ms = list(pat.finditer(h))
out = []
for i, m in enumerate(ms):
    end = ms[i+1].start() if i+1 < len(ms) else len(h)
    body = h[m.end():end]
    cut = re.search(r'<p><strong>(PARTIE|TOME|Tome)', body)
    if cut: body = body[:cut.start()]
    # headings
    body = re.sub(r'<p><strong>([^<]{2,90})</strong></p>', r'<h4>\1</h4>', body)
    # point de vigilance -> piege box (heading + following blocks until next h4 or end)
    def pv(mm):
        return '<div class="piege"><b>Point de vigilance</b>' + mm.group(1) + '</div>'
    body = re.sub(r'<h4>Point de vigilance</h4>(.*?)(?=<h4>|$)', pv, body, flags=re.S)
    body = re.sub(r'\s+', ' ', body).strip()
    vig = ''
    mv = re.search(r'<div class="piege"><b>Point de vigilance</b>(.*?)</div>', body, flags=re.S)
    if mv: vig = re.sub(r'<[^>]+>', ' ', mv.group(1)); vig = re.sub(r'\s+', ' ', vig).strip()
    out.append({'c': m.group(1)+m.group(2), 'p': parts[m.group(1)], 't': m.group(3).strip(), 'h': body, 'v': vig})
print(len(out), file=sys.stderr)
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)

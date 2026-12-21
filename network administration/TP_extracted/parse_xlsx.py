import sys, zipfile, re, xml.etree.ElementTree as ET

NS_MAIN = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
NS_REL = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
NS_PKG = '{http://schemas.openxmlformats.org/package/2006/relationships}'

def col_to_idx(ref):
    m = re.match(r'([A-Z]+)(\d+)', ref)
    col, row = m.group(1), int(m.group(2))
    n = 0
    for c in col:
        n = n*26 + (ord(c)-64)
    return row, n

def parse(path):
    z = zipfile.ZipFile(path)
    # shared strings
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
        for si in root.findall(NS_MAIN+'si'):
            txt = ''.join(t.text or '' for t in si.iter(NS_MAIN+'t'))
            shared.append(txt)
    # workbook sheet names -> rel id
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    relmap = {r.get('Id'): r.get('Target') for r in rels.findall(NS_PKG+'Relationship')}
    sheets = []
    for s in wb.find(NS_MAIN+'sheets').findall(NS_MAIN+'sheet'):
        name = s.get('name'); rid = s.get(NS_REL+'id')
        target = relmap[rid]
        if not target.startswith('xl/'):
            target = 'xl/' + target.lstrip('/')
        sheets.append((name, target))
    for name, target in sheets:
        print(f'===== SHEET: {name} =====')
        root = ET.fromstring(z.read(target))
        data = root.find(NS_MAIN+'sheetData')
        for row in data.findall(NS_MAIN+'row'):
            cells = {}
            maxc = 0
            for c in row.findall(NS_MAIN+'c'):
                ref = c.get('r'); r, ci = col_to_idx(ref)
                t = c.get('t')
                v = c.find(NS_MAIN+'v')
                isnode = c.find(NS_MAIN+'is')
                val = ''
                if t == 's' and v is not None:
                    val = shared[int(v.text)]
                elif t == 'inlineStr' and isnode is not None:
                    val = ''.join(x.text or '' for x in isnode.iter(NS_MAIN+'t'))
                elif v is not None:
                    val = v.text
                f = c.find(NS_MAIN+'f')
                if f is not None:
                    val = f'={f.text} -> {val}'
                cells[ci] = val
                maxc = max(maxc, ci)
            if cells:
                line = ' | '.join(f'{cells.get(i,"")}' for i in range(1, maxc+1))
                print(f'R{row.get("r")}: {line}')
        print()

if __name__ == '__main__':
    parse(sys.argv[1])

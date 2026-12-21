import sys, zipfile, re, xml.etree.ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

def text_of(el):
    return ''.join(t.text or '' for t in el.iter(W+'t'))

def main(path, outfile):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read('word/document.xml'))
    body = root.find(W+'body')
    out = []
    for child in body:
        tag = child.tag.split('}')[1]
        if tag == 'p':
            txt = text_of(child)
            if txt.strip():
                out.append(txt)
        elif tag == 'tbl':
            out.append('--- TABLE ---')
            for tr in child.findall(W+'tr'):
                cells = [text_of(tc) for tc in tr.findall(W+'tc')]
                out.append(' | '.join(cells))
            out.append('--- END TABLE ---')
    with open(sys.argv[2], 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

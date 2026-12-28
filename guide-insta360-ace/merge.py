import pymupdf as fitz, json, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'html')
OUT = sys.argv[1]
meta = json.load(open(os.path.join(D, 'meta.json')))
order = json.load(open(os.path.join(D, 'order.json')))
doc = fitz.open()
for m in meta:
    doc.insert_pdf(fitz.open(os.path.join(D, m['file'].replace('.html', '.pdf'))))
K = 0.75  # css px -> pt
pageof = {pid: i for i, pid in enumerate(order)}
anchor = {}
for i, m in enumerate(meta):
    for a in m['anchors']:
        anchor[a['id']] = (i, a['r'][1] * K)
for i, m in enumerate(meta):
    p = doc[i]
    for l in m['links']:
        r = fitz.Rect(*[v * K for v in l['r']])
        if l['to'] in anchor:
            pg, y = anchor[l['to']]
            p.insert_link({'kind': fitz.LINK_GOTO, 'from': r, 'page': pg, 'to': fitz.Point(0, max(0, y - 10)), 'zoom': 0})
        else:
            p.insert_link({'kind': fitz.LINK_GOTO, 'from': r, 'page': pageof[l['to']], 'to': fitz.Point(0, 0), 'zoom': 0})
toc = [[1, 'Kulit', 1], [1, 'Setup sebelum bertolak', pageof['setup'] + 1], [1, 'Mod ikut lokasi', pageof['jadual'] + 1], [1, 'Mod', pageof['mode-video'] + 1]]
names = {'video': 'Video 4K', 'slow': 'Slow Motion', 'hdr': 'Active HDR', 'pure': 'PureVideo', 'lapse': 'Timelapse', 'shift': 'TimeShift', 'free': 'FreeFrame', 'pre': 'Pre-recording'}
for n, k in enumerate(names):
    toc.append([2, f'{n+1}. {names[k]}', pageof['mode-' + k] + 1])
toc.append([1, 'Lokasi', pageof['day-1'] + 1])
for d, t in (('day-1', 'Hari 1 · Jumaat 25 Dis'), ('day-2', 'Hari 2 · Sabtu 26 Dis'), ('day-3', 'Hari 3 · Ahad 27 Dis')):
    toc.append([2, t, pageof[d] + 1])
    for aid, (pg, y) in anchor.items():
        if pg == pageof[d]:
            pass
toc += [[1, 'Mount dan penjagaan', pageof['mount'] + 1], [1, 'Kad ringkas', pageof['sheet'] + 1]]
doc.set_toc(toc)
doc.set_metadata({'title': 'Guide Insta360 Ace · Trip Perlis', 'author': 'Trip Perlis 2026'})
doc.save(OUT, garbage=4, deflate=True)
print(doc.page_count, 'pages ->', OUT)

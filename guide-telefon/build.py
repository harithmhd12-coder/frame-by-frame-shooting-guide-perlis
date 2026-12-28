import pymupdf as fitz
from PIL import Image
import io, os, sys

S = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = S + 'orig.pdf'
OUT = S + 'Guide_Tip_Angle_Shooting_Perlis_Frame_Rujukan_v2.pdf'

BG = (245/255, 241/255, 231/255)
CHIP = (233/255, 225/255, 207/255)
DARK = (20/255, 32/255, 30/255)
GREY = (0x4a/255, 0x58/255, 0x55/255)
INK = (0x14/255, 0x20/255, 0x1e/255)
ORANGE = (176/255, 63/255, 18/255)
WHITE = (1, 1, 1)
FONTS = {'r': S + 'fonts/os400.ttf', 'sb': S + 'fonts/os600.ttf', 'b': S + 'fonts/os700.ttf'}
FOBJ = {k: fitz.Font(fontfile=v) for k, v in FONTS.items()}

URL_W = 'https://www.instagram.com/p/Dfzs8RSmyZd/'
URL_K = 'https://www.instagram.com/reel/De9JkMiCLf1/'


def img_bytes(path):
    im = Image.open(path).convert('RGB')
    w, h = im.size
    tw = int(h * 4 / 3)
    if tw < w:
        x = (w - tw) // 2
        im = im.crop((x, 0, x + tw, h))
    im = im.resize((720, 540), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'JPEG', quality=82)
    return b.getvalue()


def ensure_fonts(page):
    for k, v in FONTS.items():
        page.insert_font(fontname='os' + k, fontfile=v)


def text(page, x, top, s, size, font='r', color=INK):
    # place so that visual top approx matches Segoe line-box top
    page.insert_text((x, top + size * 1.0), s, fontsize=size, fontname='os' + font, color=color)


def wrap(s, size, width, font='r'):
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if FOBJ[font].text_length(t, fontsize=size) > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def caption_h(s):
    return len(wrap(s, 15, 744)) * 20.3


def draw_example(page, y, label, url, frames, caption):
    """label line top at y; returns bottom of caption."""
    text(page, 33, y, label, 13.5, 'sb', GREY)
    lw = FOBJ['sb'].text_length(label, fontsize=13.5)
    page.insert_link({'kind': fitz.LINK_URI, 'from': fitz.Rect(33, y - 1, 33 + lw, y + 19), 'uri': url})
    iy = y + 25.6
    for i, (path, ts) in enumerate(frames):
        x = 33 + i * 252
        page.insert_image(fitz.Rect(x, iy, x + 240, iy + 180), stream=img_bytes(path))
        badge = f'{i+1}  ·  {ts}'
        bw = FOBJ['b'].text_length(badge, fontsize=12) + 16
        r = fitz.Rect(x + 8, iy + 8, x + 8 + bw, iy + 30)
        page.draw_rect(r, color=None, fill=DARK, radius=0.5)
        text(page, x + 16, iy + 10.6, badge, 12, 'b', WHITE)
        if i < 2:
            cx = x + 243
            page.draw_polyline([(cx, iy + 85), (cx + 4, iy + 90), (cx, iy + 95)], color=ORANGE, width=1.6)
    cy = iy + 188.8
    for j, line in enumerate(wrap(caption, 15, 744)):
        text(page, 33, cy + j * 20.3, line, 15, 'r', INK)
    return cy + len(wrap(caption, 15, 744)) * 20.3


def example_h(caption):
    return 25.6 + 188.8 + caption_h(caption)


# ---------- block builders: (height, draw_fn(page, y0)) ----------
def blk_examples(examples, gap_after=24.0):
    h = sum(example_h(e['caption']) + 24.0 for e in examples) - 24.0 + gap_after

    def fn(page, y0):
        y = y0
        for e in examples:
            draw_example(page, y, e['label'], e['url'], e['frames'], e['caption'])
            y += example_h(e['caption']) + 24.0
    return h, fn


def blk_note(note, height):
    def fn(page, y0):
        # original box sits 5.3pt below cut (cut at 175)
        r = fitz.Rect(33, y0 + 5.3, 777, y0 + 40.2)
        page.draw_rect(r, color=None, fill=CHIP, radius=0.08)
        text(page, 47, y0 + 10.5, note, 14, 'r', GREY)
    return height, fn


def blk_loc(label, url, frames, caption, h_target_tail):
    h = example_h(caption) + h_target_tail

    def fn(page, y0):
        draw_example(page, y0, label, url, frames, caption)
    return h, fn


def blk_bonus(items):
    # each item: heading (24 bold), then example
    def item_h(it):
        return 25.3 + 42.3 + example_h(it['caption'])
    h = sum(item_h(it) for it in items)

    def fn(page, y0):
        y = y0
        for it in items:
            text(page, 33, y + 25.3, it['title'], 24, 'b', INK)
            draw_example(page, y + 25.3 + 42.3, it['label'], it['url'], it['frames'], it['caption'])
            y += item_h(it)
    return h, fn


def blk_sources(entries):
    def fn(page, y0):
        for i, (name, url) in enumerate(entries):
            t = y0 + 18.3 + i * 80
            text(page, 33, t, name, 22, 'b', INK)
            text(page, 33, t + 33.5, url, 15, 'r', ORANGE)
            page.insert_link({'kind': fitz.LINK_URI, 'from': fitz.Rect(33, t + 2, 777, t + 58), 'uri': url})
    return 18.3 + len(entries) * 80 - 18.3, fn


# ---------- splice ----------
def splice(dst, src, pno, segments):
    sp = src[pno]
    W = sp.rect.width
    H = sum((s[2] - s[1]) if s[0] == 'orig' else s[1] for s in segments)
    page = dst[pno]
    for l in page.get_links():
        page.delete_link(l)
    for x in page.get_contents():
        dst.update_stream(x, b' ')
    dst.xref_set_key(page.xref, 'Resources', '<<>>')
    page.set_mediabox(fitz.Rect(0, 0, W, H))
    page = dst[pno]
    ensure_fonts(page)
    page.draw_rect(page.rect, color=None, fill=BG)
    links = sp.get_links()
    y = 0.0
    for s in segments:
        if s[0] == 'orig':
            _, a, b = s
            page.show_pdf_page(fitz.Rect(0, y, W, y + (b - a)), src, pno, clip=fitz.Rect(0, a, W, b))
            for l in links:
                if a <= l['from'].y0 < b:
                    nl = dict(l)
                    nl['from'] = l['from'] + (0, y - a, 0, y - a)
                    nl.pop('xref', None); nl.pop('id', None)
                    page.insert_link(nl)
            y += b - a
        else:
            _, h, fn = s
            fn(page, y)
            y += h
    return page


F = S + 'fr/'
def K(ts_list, prefix='K_'):
    return [(F + f'{prefix}{t}.jpg', f'{t}s') for t in ts_list]


EX = {
    'fg': dict(label='Contoh C  ·  Post @willieshaw (slaid 3)  ·  1.0s–7.0s', url=URL_W,
               frames=[(F + 'W3_1.0.jpg', '1.0s'), (F + 'W3_4.0.jpg', '4.0s'), (F + 'W3_7.0.jpg', '7.0s')],
               caption='Rakam dari dalam kedai melalui tingkap. Pasu bunga kering dan rak jadi lapisan depan, '
                       'orang lalu di luar. Kamera diam, biar subjek masuk sendiri.'),
    'eye1': dict(label='Contoh B  ·  Reel @karolinklueppel  ·  18.0s–19.4s', url=URL_K,
                 frames=K(['18.0', '18.7', '19.4']),
                 caption='Kamera turun ke rumput, paras mata budak yang berbaring. Rapat dengan subjek, '
                         'biar gerakan mereka penuhi bingkai.'),
    'eye2': dict(label='Contoh C  ·  Post @willieshaw (slaid 2)  ·  0.5s–4.5s', url=URL_W,
                 frames=[(F + 'W2_0.5.jpg', '0.5s'), (F + 'W2_2.5.jpg', '2.5s'), (F + 'W2_4.5.jpg', '4.5s')],
                 caption='Pegang telefon rendah, jalan seiring basikal. Pesan reel: angkat, halakan, rakam. '
                         'Tak perlu gear besar.'),
    'low1': dict(label='Contoh C  ·  Reel @karolinklueppel  ·  20.4s–22.0s', url=URL_K,
                 frames=K(['20.4', '21.2', '22.0']),
                 caption='Telefon hampir cecah tanah, bunga dekat lensa melawan langit biru. '
                         'Langit jadi latar yang bersih.'),
    'low2': dict(label='Contoh D  ·  Reel @karolinklueppel  ·  25.0s–26.4s', url=URL_K,
                 frames=K(['25.0', '25.7', '26.4']),
                 caption='Baring bawah pokok, halakan terus ke atas. Dahan jadi corak, matahari mengintai di celah daun.'),
    'top': dict(label='Contoh B  ·  Reel @karolinklueppel  ·  30.0s–31.4s', url=URL_K,
                frames=K(['30.0', '30.7', '31.4']),
                caption='Telefon rata di atas meja penuh kertas dan alat lukis. Tangan masuk dari tepi bingkai: '
                        'inilah top-down sebenar untuk hidangan atau aktiviti di meja.'),
    'sil1': dict(label='Contoh B  ·  Reel @karolinklueppel  ·  7.5s–9.1s', url=URL_K,
                 frames=K(['7.5', '8.3', '9.1']),
                 caption='Orang berdiri depan akuarium yang terang: badan jadi hitam penuh. '
                         'Kunci exposure pada bahagian terang, bukan pada orang.'),
    'sil2': dict(label='Contoh C  ·  Post @willieshaw (slaid 4)  ·  0.5s–4.5s', url=URL_W,
                 frames=[(F + 'W4_0.5.jpg', '0.5s'), (F + 'W4_2.5.jpg', '2.5s'), (F + 'W4_4.5.jpg', '4.5s')],
                 caption='Rakam melawan matahari: cahaya di belakang subjek, bayang panjang ke arah kamera. '
                         'Kontras tinggi walaupun subjek tak jadi hitam penuh.'),
}


def loc_ex(key, prefix_drop=True):
    e = dict(EX[key])
    # location pages show label without "Contoh X  ·  "
    e['label'] = e['label'].split('  ·  ', 1)[1]
    return e


def main():
    src = fitz.open(SRC)
    dst = fitz.open(SRC)

    def guna(pno):
        return src[pno].search_for('GUNA DI LOKASI INI')[0].y0 - 1

    def frame_page(pno, keys, note=None):
        g = guna(pno)
        segs = []
        if note:
            segs += [('orig', 0, 175), ('new',) + blk_note(note, 45), ('orig', 220, g)]
        else:
            segs += [('orig', 0, g)]
        segs += [('new',) + blk_examples([EX[k] for k in keys]), ('orig', g, src[pno].rect.height)]
        splice(dst, src, pno, segs)

    frame_page(3, ['fg'])                 # Foreground
    frame_page(9, ['eye1', 'eye2'])       # Handheld eye level
    frame_page(11, ['low1', 'low2'])      # Low angle
    frame_page(13, ['top'], note='Contoh B dari reel baru ialah top-down sebenar di atas meja. Contoh A tunjuk posisi kamera yang sama.')
    frame_page(15, ['sil1', 'sil2'], note='Contoh B ialah silhouette penuh. Contoh A dan C ialah backlight: subjek masih nampak sedikit.')

    # location pages: swap Silhouette (7) and Top-down (6) sections to the new, closer frames
    for pno in range(18, 35):
        p = src[pno]
        segs, cur = [], 0.0
        lines = []
        for b in p.get_text('dict')['blocks']:
            if b['type'] == 0:
                for l in b['lines']:
                    lines.append((l['bbox'][1], l['bbox'][3], ''.join(s['text'] for s in l['spans'])))
        lines.sort()
        heads = [i for i, l in enumerate(lines) if l[2].startswith('Silhouette') or l[2].replace('‐', '-').startswith('Top-down')]
        for hi in heads:
            key = 'sil1' if lines[hi][2].startswith('Silhouette') else 'top'
            # find the "Reel @..." line after heading, then caption lines until next gap
            ri = next(i for i in range(hi, len(lines)) if lines[i][2].startswith('Reel @'))
            r_top = lines[ri][0]
            imgs = [b['bbox'] for b in p.get_text('dict')['blocks'] if b['type'] == 1 and b['bbox'][1] > r_top]
            img_bot = min(imgs, key=lambda bb: bb[1])[3]
            cap = [l for l in lines if img_bot < l[0] < img_bot + 70 and not l[2].startswith(('1 ', '2 ', '3 '))]
            cap_end = max(l[1] for l in cap)
            # next element after caption
            nxt = [l[0] for l in lines if l[0] > cap_end + 2]
            seg_end = cap_end + 0.5
            e = loc_ex(key)
            h = example_h(e['caption']) + 0.5 + (cap_end - (img_bot + 8.8 + len(cap) * 20.3))
            segs += [('orig', cur, r_top - 0.5)]
            segs += [('new', example_h(e['caption']) + 1.0,
                      (lambda e: lambda page, y: draw_example(page, y + 0.5, e['label'], e['url'], e['frames'], e['caption']))(e))]
            cur = seg_end
        if heads:
            segs += [('orig', cur, p.rect.height)]
            splice(dst, src, pno, segs)
            print('loc page', pno + 1, len(heads))

    # bonus page
    p = src[35]
    cut = 1080.0
    bonus = blk_bonus([
        dict(title='Tripod: kunci frame, kemudian masuk', label='Post @willieshaw (slaid 5)  ·  0.5s–4.5s', url=URL_W,
             frames=[(F + 'W5_0.5.jpg', '0.5s'), (F + 'W5_3.0.jpg', '3.0s'), (F + 'W5_4.5.jpg', '4.5s')],
             caption='Letak telefon atas tripod, kunci frame, biar keluarga bergerak dalam bingkai. '
                     'Lepas itu anda sendiri masuk, supaya jurukamera pun ada dalam video.'),
        dict(title='Dapat shot, simpan kamera', label='Post @willieshaw (slaid 6)  ·  0.5s–6.0s', url=URL_W,
             frames=[(F + 'W6_0.5.jpg', '0.5s'), (F + 'W6_3.0.jpg', '3.0s'), (F + 'W6_6.0.jpg', '6.0s')],
             caption='Rakam beberapa saat yang cukup, kemudian simpan telefon dan nikmati trip bersama keluarga.'),
    ])
    splice(dst, src, 35, [('orig', 0, cut), ('new',) + bonus, ('orig', cut, p.rect.height)])

    # sources page
    srcs = blk_sources([('@willieshaw', URL_W), ('@karolinklueppel', URL_K)])
    splice(dst, src, 36, [('orig', 0, 300), ('new', 160, srcs[1]), ('orig', 300, src[36].rect.height)])

    dst.set_toc(src.get_toc())
    dst.save(OUT, garbage=4, deflate=True, clean=True)
    print('saved', OUT)


main()

"""Generate HTML pages for the Insta360 Ace guide (one HTML file per PDF page)."""
import json, os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'html')
os.makedirs(OUT, exist_ok=True)
E = html.escape

CSS = """
@page { margin: 0 }
* { box-sizing: border-box }
html, body { margin: 0; padding: 0; background: #f5f1e7 }
body { width: 1080px; font-family: 'Inter', sans-serif; color: #14201e; -webkit-print-color-adjust: exact; print-color-adjust: exact }
.page { padding: 44px 44px 60px }
.top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 30px }
.chip { display: inline-block; background: #14201e; color: #f5f1e7; font-weight: 700; font-size: 20px; letter-spacing: 1.6px; padding: 9px 22px; border-radius: 999px; text-transform: uppercase }
.chip.or { background: #b03f12 }
.meta { font-size: 19px; color: #4a5855 }
.back { font-size: 19px; color: #b03f12; font-weight: 600; text-decoration: none }
h1 { font-size: 66px; line-height: 1.08; margin: 0 0 14px; letter-spacing: -1.2px; font-weight: 800 }
h2 { font-size: 34px; margin: 0 0 10px; letter-spacing: -0.4px }
h3 { font-size: 22px; color: #b03f12; letter-spacing: 1px; text-transform: uppercase; margin: 30px 0 14px; font-weight: 800 }
.lead { font-size: 25px; line-height: 1.45; color: #4a5855; margin: 0 0 30px }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 26px 30px }
.tile .art { position: relative; border-radius: 22px; overflow: hidden; height: 250px }
.tile .art svg { width: 100%; height: 100%; display: block }
.num { position: absolute; left: 16px; top: 16px; width: 48px; height: 48px; border-radius: 50%; background: #14201e; color: #fff; font-weight: 800; font-size: 24px; display: flex; align-items: center; justify-content: center }
.tile .name { font-size: 30px; font-weight: 800; margin: 14px 0 4px }
.tile .sub { font-size: 21px; color: #4a5855 }
.tag { display: inline-block; margin-top: 8px; font-size: 17px; font-weight: 700; background: #e9e1cf; border-radius: 999px; padding: 4px 12px; color: #14201e }
.foot { margin-top: 44px; font-size: 20px; color: #4a5855 }
.hero { position: relative; border-radius: 26px; overflow: hidden; height: 430px; margin-bottom: 26px }
.hero svg { width: 100%; height: 100%; display: block }
.pos { position: absolute; left: 22px; top: 22px; background: #fff; border-radius: 16px; padding: 14px 18px; width: 300px }
.pos b { display: block; font-size: 17px; color: #4a5855; margin-bottom: 6px; font-weight: 600 }
.pos .v { font-size: 22px; font-weight: 800; line-height: 1.3 }
.steps { margin: 0; padding: 0; list-style: none }
.steps li { display: flex; gap: 16px; align-items: flex-start; font-size: 25px; line-height: 1.4; margin-bottom: 14px }
.steps li span.n { flex: none; width: 36px; height: 36px; border-radius: 50%; background: #b03f12; color: #fff; font-weight: 800; font-size: 19px; display: flex; align-items: center; justify-content: center; margin-top: 2px }
.set { display: grid; grid-template-columns: 1fr 1fr; gap: 12px }
.set div { background: #fff; border-radius: 14px; padding: 14px 18px }
.set b { display: block; font-size: 16px; color: #4a5855; font-weight: 600; letter-spacing: .5px; text-transform: uppercase; margin-bottom: 4px }
.set span { font-size: 23px; font-weight: 700 }
.pills { display: flex; flex-wrap: wrap; gap: 12px }
.pill { background: #e9e1cf; border-radius: 999px; padding: 9px 20px; font-size: 22px; font-weight: 600; color: #14201e; text-decoration: none }
.pill.d { background: #14201e; color: #f5f1e7 }
.warn { background: #fbe3d6; border-left: 6px solid #b03f12; border-radius: 12px; padding: 16px 20px; font-size: 22px; line-height: 1.45; margin-top: 24px }
.note { background: #e9e1cf; border-radius: 12px; padding: 14px 20px; font-size: 20px; line-height: 1.45; color: #4a5855 }
.cardrow { display:flex; justify-content: space-between; align-items: center; margin-top: 30px; font-size: 21px; font-weight: 700 }
.dots span { display:inline-block; width: 13px; height: 13px; border-radius: 50%; background: #d6d2c6; margin-left: 7px }
.dots span.on { background: #14201e }
table { width: 100%; border-collapse: collapse }
.legend { background: #e9e1cf; border-radius: 18px; padding: 18px 22px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px 10px; margin-bottom: 26px }
.lg { display: flex; align-items: center; gap: 10px; font-size: 20px; font-weight: 600 }
.b { flex: none; width: 34px; height: 34px; border-radius: 50%; background: #14201e; color: #fff; font-weight: 800; font-size: 17px; display: inline-flex; align-items: center; justify-content: center }
.day { background: #14201e; color: #f5f1e7; font-weight: 800; font-size: 22px; letter-spacing: 1.5px; padding: 12px 22px; border-radius: 12px; margin: 24px 0 6px }
.row { display: grid; grid-template-columns: 290px 1fr; padding: 14px 0; border-bottom: 1.5px solid #e2d9c5; align-items: center }
.row .loc { font-size: 25px; font-weight: 800; text-decoration: none; color: #14201e; display:block }
.row .t { font-size: 18px; color: #4a5855 }
.row .ms { display: flex; gap: 20px; flex-wrap: wrap }
.m { display: inline-flex; align-items: center; gap: 8px; font-size: 20px; font-weight: 600; text-decoration: none; color: #14201e }
.lp { border-top: 1.5px solid #e2d9c5; padding: 26px 0 22px }
.lp .hd { display: flex; justify-content: space-between; align-items: baseline }
.lp .hd .nm { font-size: 34px; font-weight: 800 }
.lp .hd .tm { font-size: 20px; color: #4a5855 }
.lp .ms { display: flex; gap: 12px; flex-wrap: wrap; margin: 12px 0 14px }
.mp { display: inline-flex; align-items: center; gap: 8px; background: #fff; border-radius: 999px; padding: 6px 16px 6px 6px; font-size: 20px; font-weight: 700; text-decoration: none; color: #14201e }
.mp.first { background: #14201e; color: #f5f1e7 }
.mp.first .b { background: #b03f12 }
.kv { display: grid; grid-template-columns: 150px 1fr; gap: 6px 14px; font-size: 21px; line-height: 1.45 }
.kv b { color: #4a5855; font-weight: 600 }
.ang { color: #4a5855; font-size: 19px; margin-top: 8px }
.check li { font-size: 23px; line-height: 1.45; margin-bottom: 12px }
.check { padding-left: 0; list-style: none; margin: 0 }
.check li:before { content: '☐'; margin-right: 12px; color: #b03f12; font-weight: 800 }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 26px }
.box { background: #fff; border-radius: 18px; padding: 22px 24px }
.box h4 { margin: 0 0 8px; font-size: 25px }
.box p { margin: 0; font-size: 21px; line-height: 1.45; color: #31403d }
.sheet { width: 100%; border-collapse: separate; border-spacing: 0 8px }
.sheet td { background: #fff; padding: 14px 16px; font-size: 21px; vertical-align: middle }
.sheet td:first-child { border-radius: 12px 0 0 12px; width: 60px }
.sheet td:last-child { border-radius: 0 12px 12px 0 }
.sheet .mn { font-weight: 800; font-size: 23px }
.sheet .st { font-weight: 700 }
.small { font-size: 18px; color: #4a5855; line-height: 1.5 }
"""

# ---------------- illustrations (flat SVG, 1000x500 viewBox) ----------------
def svg(body, bg='#dfe6e1'):
    return f'<svg viewBox="0 0 1000 500" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><rect width="1000" height="500" fill="{bg}"/>{body}</svg>'

hills = '<path d="M0 330 L180 200 L330 300 L500 170 L690 300 L840 210 L1000 300 V500 H0Z" fill="#b8cbc4"/><path d="M0 390 L220 280 L420 370 L640 260 L860 360 L1000 320 V500 H0Z" fill="#8fb0a5"/>'
ART = {
 'video': svg(hills + '<path d="M0 430 H1000 V500 H0Z" fill="#5f8a7d"/>'
              '<g transform="translate(560 250)"><rect x="0" y="0" width="70" height="150" rx="20" fill="#c55a25"/><circle cx="35" cy="-25" r="30" fill="#f1d4b8"/><rect x="-40" y="150" width="35" height="80" fill="#3b3b3b"/><rect x="75" y="150" width="35" height="80" fill="#3b3b3b"/></g>'
              '<rect x="300" y="230" width="140" height="100" rx="14" fill="#14201e"/><circle cx="370" cy="280" r="30" fill="#2f4a45" stroke="#9ab" stroke-width="6"/><path d="M440 260 L560 210 M440 300 L560 400" stroke="#14201e" stroke-dasharray="10 8" stroke-width="4"/>'
              '<circle cx="820" cy="110" r="55" fill="#f6e4c7"/>'),
 'slow': svg('<rect y="300" width="1000" height="200" fill="#7fb6c4"/>'
             + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity="{o}"/>' for x, y, r, o in [(420,230,16,.9),(470,190,12,.8),(520,160,9,.7),(570,140,7,.6),(620,130,5,.5),(380,260,10,.8),(450,250,7,.7),(500,220,6,.6)])
             + '<path d="M300 300 Q420 200 560 300" stroke="#fff" stroke-width="10" fill="none" opacity=".7"/>'
             + '<g fill="#b03f12" font-family="Inter" font-weight="800" font-size="64"><text x="700" y="150">120</text><text x="700" y="210" font-size="34" fill="#14201e">fps</text></g>', '#d8ecef'),
 'hdr': svg('<rect width="1000" height="260" fill="#f2a65a"/><rect y="140" width="1000" height="120" fill="#f6c27d"/><circle cx="640" cy="250" r="80" fill="#fff1d0"/><rect y="260" width="1000" height="240" fill="#2c3e4a"/>'
            '<path d="M640 260 L600 500 H680Z" fill="#f6c27d" opacity=".5"/><g fill="#1a1a1a"><rect x="150" y="190" width="18" height="90"/><path d="M110 200 Q160 120 210 200Z"/><rect x="260" y="235" width="300" height="20"/></g>'
            '<g font-family="Inter" font-weight="800"><rect x="760" y="40" width="190" height="64" rx="32" fill="#14201e"/><text x="790" y="84" font-size="34" fill="#fff">HDR</text></g>', '#f2a65a'),
 'pure': svg('<rect width="1000" height="500" fill="#1d2a3a"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#fff"/>' for x, y in [(100,60),(220,120),(340,50),(480,90),(610,40),(760,110),(880,70),(940,150)])
             + '<path d="M0 360 H1000 V500 H0Z" fill="#11181f"/>' + ''.join(f'<rect x="{x}" y="{y}" width="34" height="{500-y}" fill="#2b3a4a"/><rect x="{x+8}" y="{y+14}" width="10" height="10" fill="#f6d78a"/>' for x, y in [(80,280),(130,250),(600,270),(660,230),(720,290)])
             + '<circle cx="840" cy="110" r="46" fill="#f3e9c6"/><circle cx="862" cy="96" r="46" fill="#1d2a3a"/>'
             + '<g transform="translate(380 230)"><rect width="200" height="140" rx="18" fill="#0b1014" stroke="#4d6a6a" stroke-width="5"/><circle cx="100" cy="70" r="44" fill="#22313b" stroke="#9fc" stroke-width="5"/></g>'),
 'lapse': svg(hills + '<path d="M0 430 H1000 V500 H0Z" fill="#5f8a7d"/>'
              + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="90" ry="26" fill="#fff" opacity="{o}"/>' for x, y, o in [(150,90,.35),(330,90,.55),(510,90,.75),(690,90,.95)])
              + '<path d="M180 90 H720" stroke="#b03f12" stroke-width="5" stroke-dasharray="14 10"/><path d="M720 75 L750 90 L720 105Z" fill="#b03f12"/>'
              + '<g transform="translate(450 280)"><path d="M50 40 L0 190 M50 40 L100 190 M50 40 L50 190" stroke="#14201e" stroke-width="7"/><rect x="10" y="0" width="80" height="50" rx="10" fill="#14201e"/></g>'),
 'shift': svg('<path d="M0 500 L420 230 H580 L1000 500Z" fill="#7b7f84"/><path d="M500 240 V500" stroke="#f5f1e7" stroke-width="8" stroke-dasharray="40 30"/>'
              '<rect y="150" width="1000" height="80" fill="#8fb0a5"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5f8a7d"/>' for x, y, r in [(120,210,70),(250,200,50),(780,205,60),(900,215,80)])
              + ''.join(f'<path d="M{x} 380 L{x+60} 330" stroke="#fff" stroke-width="6" opacity=".7"/>' for x in (150, 250, 690, 790))
              + '<g font-family="Inter" font-weight="800"><rect x="420" y="40" width="160" height="64" rx="32" fill="#14201e"/><text x="455" y="84" font-size="34" fill="#fff">10×</text></g>', '#d6e3ea'),
 'free': svg(hills + '<path d="M0 430 H1000 V500 H0Z" fill="#5f8a7d"/>'
             '<rect x="200" y="70" width="600" height="400" fill="none" stroke="#14201e" stroke-width="6"/>'
             '<rect x="200" y="140" width="600" height="300" fill="none" stroke="#b03f12" stroke-width="6" stroke-dasharray="16 10"/>'
             '<rect x="410" y="70" width="180" height="400" fill="#fff" opacity=".35" stroke="#2c6a8a" stroke-width="6" stroke-dasharray="16 10"/>'
             '<g font-family="Inter" font-weight="800" font-size="30"><text x="215" y="110" fill="#14201e">4:3</text><text x="620" y="180" fill="#b03f12">16:9</text><text x="440" y="110" fill="#2c6a8a">9:16</text></g>'),
 'pre': svg('<rect width="1000" height="500" fill="#efe2cc"/>'
            + ''.join(f'<rect x="{x}" y="200" width="110" height="110" rx="10" fill="{c}"/>' for x, c in [(120,'#c9bba1'),(250,'#c9bba1'),(380,'#c9bba1'),(510,'#b03f12'),(640,'#8fb0a5'),(770,'#8fb0a5')])
            + '<path d="M120 350 H480" stroke="#4a5855" stroke-width="6"/><text x="160" y="395" font-family="Inter" font-size="28" font-weight="700" fill="#4a5855">rakaman awal</text>'
            + '<path d="M565 150 V330" stroke="#14201e" stroke-width="6"/><circle cx="565" cy="135" r="20" fill="#b03f12"/><text x="600" y="145" font-family="Inter" font-size="30" font-weight="800" fill="#14201e">tekan butang</text>'),
}

MODES = [
 dict(k='video', short='Ragu-ragu, landskap, keluarga', name='Video 4K', sub='Mod asas untuk hampir semua shot', tag='4K · 30fps · 16:9',
      lead='Mod harian. Rakam klip pendek 10–20 saat, kamera stabil dengan FlowState.',
      when='Jalan-jalan, landskap, shot keluarga. Kalau ragu, guna mod ini.',
      settings=[('Resolusi', '4K 16:9'), ('Frame rate', '30fps (60fps jika banyak gerak)'), ('Untuk Reels', '4K 4:3, crop 9:16 dalam app'), ('Warna', 'Standard')],
      steps=['Pilih Video, set 4K 30fps. Hidupkan grid pada skrin.', 'Pegang kamera paras dada, gerak perlahan. Satu idea, satu klip.', 'Rakam 10–20 saat, berhenti, tukar angle. Lebih mudah edit nanti.'],
      angles=[4, 2, 1], locs=['Kg Warna Warni', 'Padang Besar', 'Masjid Alwi', 'Timah Tasoh', 'Bukit Keteri', 'Gunung Jerai'],
      warn='Siang terik di Perlis: turunkan EV -0.3 hingga -0.7 supaya langit tak putih.'),
 dict(k='slow', short='Air, budak berlari, burung', name='Slow Motion', sub='Air, rambut, budak berlari', tag='4K · 120fps',
      lead='Gerakan laju jadi perlahan dan dramatik. Sesuai untuk detik pendek 3–5 saat.',
      when='Percikan air, ombak, burung terbang, budak melompat, tuang minuman.',
      settings=[('Resolusi', '4K 16:9 · 120fps'), ('Lebih perlahan', '1080p · 240fps'), ('Cahaya', 'Siang sahaja'), ('Audio', 'Tiada (tambah muzik)')],
      steps=['Pilih Slow Motion, set 4K 120fps.', 'Mula rakam 2 saat sebelum aksi berlaku.', 'Pegang kamera diam; biar subjek yang bergerak.'],
      angles=[4, 5], locs=['Timah Tasoh', 'Pasar Terapung', 'Peram Cafe', 'Kuala Perlis pagi'],
      warn='Slow Motion perlukan banyak cahaya. Dalam gua atau waktu malam, gambar jadi gelap dan berbintik.'),
 dict(k='hdr', short='Sunset, langit terang', name='Active HDR', sub='Langit terang, sunset, matahari', tag='4K · 30fps',
      lead='Langit dan bayang sama-sama jelas. Paling sesuai untuk senja di jeti.',
      when='Matahari terbit atau terbenam, langit terang di belakang orang, bawah pokok rendang.',
      settings=[('Mod', 'Active HDR'), ('Resolusi', '4K 16:9 · 30fps'), ('Gerakan', 'Perlahan'), ('Warna', 'Standard')],
      steps=['Pilih Active HDR, set 4K 30fps.', 'Halakan ke matahari terbenam, letak ufuk di garis grid bawah.', 'Gerak sangat perlahan atau letak atas tripod.'],
      angles=[2, 7], locs=['Kuala Perlis senja', 'Nipah Klasik', 'Sunset kedua di jeti', 'Wang Kelian', 'Kuala Perlis pagi'],
      warn='Nak silhouette hitam (angle 7)? Jangan guna HDR. Guna Video biasa dan turunkan EV ke -1.0.'),
 dict(k='pure', short='Malam, dalam gua', name='PureVideo', sub='Malam dan tempat gelap', tag='4K · 30fps',
      lead='Mod cahaya malap: kurangkan bintik pada video malam dan dalam gua.',
      when='Lepas Maghrib, dalam Gua Kelam, dalam bas malam, lampu jeti.',
      settings=[('Mod', 'PureVideo'), ('Resolusi', '4K 16:9 · 30fps'), ('Pegang', 'Statik atau tripod'), ('Cahaya', 'Cari sumber lampu')],
      steps=['Pilih PureVideo.', 'Letak kamera di atas tempat stabil: pagar, beg atau tripod mini.', 'Gerak perlahan; gerakan laju jadi kabur dalam gelap.'],
      angles=[3, 7], locs=['Gua Kelam', 'Kuala Perlis senja', 'Bas pulang'],
      warn='Jangan halakan terus ke lampu terang yang dekat. Rakam dari sisi supaya cahaya jatuh pada subjek.'),
 dict(k='lapse', short='Kabus, awan, sunset (tripod)', name='Timelapse', sub='Awan, kabus dan matahari bergerak', tag='Tripod · selang 2s',
      lead='Kamera diam, masa berlari. 15 minit jadi 15 saat video.',
      when='Kabus Wang Kelian, awan Gunung Jerai, matahari terbenam di jeti.',
      settings=[('Selang', '2s awan · 1s sunset'), ('Tempoh', '15–20 minit'), ('Mount', 'Tripod mini'), ('Hasil', '≈15 saat video')],
      steps=['Pasang kamera atas tripod di tempat yang tiada orang lalu.', 'Pilih Timelapse, set selang 2 saat. Kunci frame, jangan sentuh lagi.', 'Biar jalan 15 minit sambil anda rakam dengan telefon.'],
      angles=[1, 2], locs=['Wang Kelian', 'Kuala Perlis senja', 'Sunset kedua di jeti', 'Masjid Alwi', 'Gunung Jerai'],
      warn='Bateri: timelapse 20 minit guna banyak kuasa. Mula dengan bateri penuh atau sambung powerbank.'),
 dict(k='shift', short='Dalam kenderaan, jalan jauh', name='TimeShift', sub='Hyperlapse sambil bergerak', tag='Laju 10×',
      lead='Perjalanan panjang jadi beberapa saat yang laju dan licin.',
      when='Dalam kenderaan naik Gunung Jerai, jalan kaki di kampung, bas pulang.',
      settings=[('Mod', 'TimeShift'), ('Kelajuan', '10× (jalan) · 30× (kereta)'), ('Rakam', '1–3 minit'), ('Pegang', 'Lurus ke depan')],
      steps=['Pilih TimeShift, set kelajuan.', 'Untuk tingkap kenderaan: rapatkan kamera ke cermin supaya tiada pantulan.', 'Jalan atau bergerak lurus dan sekata; elak pusing kamera.'],
      angles=[8, 3], locs=['Perjalanan ke Jerai', 'Kampung Wai', 'Bas pulang'],
      warn='Jalan berliku ke Gunung Jerai: pegang kamera dengan dua tangan atau sandarkan pada tingkap.'),
 dict(k='free', short='Moving POV, untuk Reels', name='FreeFrame', sub='Rakam sekali, pilih saiz nanti', tag='4K · 4:3',
      lead='Rakam frame 4:3 yang luas. Dalam app, pilih 16:9 untuk YouTube atau 9:16 untuk Reels.',
      when='Moving POV, jalan sambil rakam, bila tak pasti nak post di mana.',
      settings=[('Mod', 'FreeFrame Video'), ('Resolusi', '4K 4:3 · 30fps'), ('Edit', 'Reframe dalam app Insta360'), ('Sesuai', 'Reels dan YouTube')],
      steps=['Pilih FreeFrame Video, set 4K 30fps.', 'Letak subjek di tengah; ruang tepi akan dipotong nanti.', 'Dalam app Insta360, pilih nisbah 9:16 atau 16:9 dan export.'],
      angles=[8, 4, 3], locs=['Gua Kelam', 'Kampung Wai', 'Padang Besar', 'Bukit Keteri', 'Pasar Terapung', 'Gunung Jerai'],
      warn='Fail FreeFrame perlu diproses dalam app Insta360 dulu sebelum guna dalam CapCut atau app lain.'),
 dict(k='pre', short='Detik spontan budak', name='Pre-recording', sub='Tangkap detik yang tak dijangka', tag='Simpan awal',
      lead='Kamera simpan beberapa saat sebelum butang ditekan. Detik spontan tak terlepas.',
      when='Budak buat perkara lucu, gelak keluarga, tawar-menawar di pasar, makanan sampai.',
      settings=[('Mod', 'Pre-recording'), ('Resolusi', '4K 16:9 · 30fps'), ('Gunakan', 'Bila menunggu detik'), ('Alternatif', 'Loop Recording')],
      steps=['Pilih Pre-recording, kamera mula standby.', 'Halakan ke arah aksi dan tunggu.', 'Tekan butang selepas detik berlaku; beberapa saat sebelumnya ikut tersimpan.'],
      angles=[1, 4], locs=['Padang Besar', 'Kg Warna Warni', 'Peram Cafe', 'Bas pulang'],
      warn='Mod standby guna bateri walaupun belum rakam. Matikan bila tak perlu.'),
]
for i, m in enumerate(MODES):
    m['i'] = i + 1
MI = {m['k']: m for m in MODES}

PHONE_ANGLES = {1: 'Foreground', 2: 'Symmetry', 3: 'Frame within a frame', 4: 'Handheld, eye level', 5: 'Low angle', 6: 'Top-down', 7: 'Silhouette', 8: 'Moving POV'}

DAYS = [
 ('HARI 1 · JUMAAT 25 DIS', [
  ('Wang Kelian', '07:00–09:00', ['lapse', 'hdr', 'free'], 'Tripod mini',
   'Timelapse 2s selama 15 minit untuk kabus. Kemudian Active HDR 4K30 untuk pemandangan.',
   'Pasang timelapse dulu, kemudian rakam dengan telefon sambil menunggu.', [1, 7, 8]),
  ('Gua Kelam', '09:00–10:00', ['pure', 'free'], 'Pegang tangan',
   'PureVideo 4K30 dalam gua. FreeFrame 4K 4:3 di titian.',
   'Jangan guna Slow Motion dalam gua; cahaya tak cukup.', [2, 3, 4]),
  ('Padang Besar', '10:30–12:30', ['pre', 'video', 'free'], 'Pegang tangan',
   'Pre-recording untuk detik di gerai. Video 4K30 untuk suasana pasar.',
   'Kawasan sesak: pakai tali pergelangan, pegang kamera paras dada.', [2, 1, 5]),
  ('Timah Tasoh', '13:00–15:00', ['slow', 'video'], 'Pegang tangan',
   'Slow Motion 4K120 untuk air dan angin. Video 4K30, EV -0.5.',
   'Matahari tegak: cari bayang pokok untuk shot keluarga.', [4, 1]),
  ('Bukit Keteri', '15:20–15:40', ['free', 'video'], 'Pegang tangan',
   'FreeFrame 4K 4:3 sahaja; pilih saiz video nanti.',
   'Hanya 20 minit: guna satu mod, jangan sibuk tukar setting.', [1, 4]),
  ('Kuala Perlis senja', '17:50–20:00', ['hdr', 'lapse', 'pure'], 'Tripod mini',
   'Active HDR sebelum 19:15. Timelapse 1s untuk sunset. PureVideo selepas gelap.',
   'Silhouette di jeti: Video biasa, EV -1.0, bukan HDR.', [2, 7, 3, 6]),
 ]),
 ('HARI 2 · SABTU 26 DIS', [
  ('Kampung Wai', '09:15–11:30', ['free', 'shift', 'video'], 'Pegang tangan',
   'FreeFrame untuk Moving POV. TimeShift 10× untuk laluan panjang.',
   'Jalan perlahan dan sekata; kamera paras dada, lurus ke depan.', [3, 8, 5]),
  ('Kg Warna Warni', '12:00–13:00', ['video', 'pre'], 'Tongkat selfie',
   'Video 4K 4:3 untuk Reels. Pre-recording untuk aksi budak.',
   'Flip skrin ke depan untuk shot keluarga depan dinding warna.', [1, 3, 4]),
  ('Masjid Alwi', '13:30–14:30', ['video', 'lapse'], 'Tripod mini',
   'Video 4K30 dari paras tanah untuk low angle. Timelapse awan atas kubah.',
   'Matikan bunyi kamera dan hormati jemaah; pakaian sopan.', [5, 2, 3]),
  ('Peram Cafe', '14:30–15:30', ['video', 'pre', 'slow'], 'Tongkat selfie',
   'Video 4K30 top-down dari tongkat selfie. Slow Motion untuk tuang minuman.',
   'Tongkat selfie terus di atas meja = top-down tanpa berdiri atas kerusi.', [6, 1]),
  ('Pasar Terapung', '15:40–17:30', ['slow', 'free', 'video'], 'Tali pergelangan',
   'Slow Motion untuk air dan perahu. FreeFrame untuk jalan di jeti.',
   'Kamera kalis air hingga 10m, tapi tetap pakai tali supaya tak hanyut.', [5, 1]),
  ('Nipah Klasik', '18:00–18:30', ['hdr', 'video'], 'Pegang tangan',
   'Active HDR 4K30 untuk langit. Video EV -1.0 untuk silhouette.',
   'Rakam ke arah matahari; minta keluarga berdiri melawan langit.', [7, 1]),
  ('Sunset kedua di jeti', '18:55–19:30', ['lapse', 'hdr'], 'Tripod mini',
   'Timelapse selang 1s selama 15 minit.',
   'Letak tripod di hujung jeti, ufuk di garis grid bawah.', [2, 7]),
 ]),
 ('HARI 3 · AHAD 27 DIS', [
  ('Kuala Perlis pagi', '07:00–08:55', ['hdr', 'slow', 'video'], 'Pegang tangan',
   'Active HDR untuk cahaya pagi. Slow Motion untuk burung dan ombak kecil.',
   'Cahaya pagi lembut: masa terbaik untuk shot keluarga di jeti.', [2, 1, 4]),
  ('Perjalanan ke Jerai', '11:00–13:30', ['shift'], 'Rapat pada tingkap',
   'TimeShift 30× dari tingkap kenderaan, 2–3 minit setiap klip.',
   'Rapatkan kamera ke cermin supaya tiada pantulan dalam kenderaan.', [3, 8]),
  ('Gunung Jerai', '14:30–16:00', ['lapse', 'free', 'video'], 'Tripod mini',
   'Timelapse awan 2s. FreeFrame untuk pandangan dari puncak.',
   'Udara lembap di puncak: lap kanta sebelum setiap rakaman.', [1, 3, 6, 4]),
  ('Bas pulang', '16:00–22:30', ['shift', 'pure', 'pre'], 'Rapat pada tingkap',
   'TimeShift dari tingkap waktu siang. PureVideo selepas gelap.',
   'Cas kamera dengan powerbank dan backup klip ke telefon dalam bas.', [3, 7, 8]),
 ]),
]

def slug(s):
    return 'loc-' + ''.join(c.lower() if c.isalnum() else '-' for c in s)

def badge(n):
    return f'<span class="b">{n}</span>'

def doc(body, pid):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="page" id="{pid}">{body}</div></body></html>'

pages = []  # (pid, html)

def top(chip, right='Insta360 Ace · Shooting Perlis', orc=False, back=None):
    r = f'<a class="back" data-goto="{back[0]}">{back[1]}</a>' if back else f'<span class="meta">{right}</span>'
    return f'<div class="top"><span class="chip{" or" if orc else ""}">{chip}</span>{r}</div>'

# cover
tiles = ''.join(
    f'<div class="tile" data-goto="mode-{m["k"]}"><div class="art">{ART[m["k"]]}<div class="num">{m["i"]}</div></div>'
    f'<div class="name">{m["name"]}</div><div class="sub">{m["sub"]}</div><span class="tag">{m["tag"]}</span></div>' for m in MODES)
pages.append(('cover', doc(
    top('Guide Insta360 Ace') +
    '<h1>8 Mod Insta360 Ace untuk Trip Perlis</h1>'
    '<p class="lead">Pasangan kepada guide angle telefon. Telefon untuk angle, Insta360 Ace untuk mod khas: '
    'slow motion, timelapse, sunset dan malam. Tekan mana-mana mod untuk cara guna.</p>'
    f'<div class="grid">{tiles}</div>'
    '<div class="pills" style="margin-top:34px"><a class="pill d" data-goto="setup">Setup sebelum bertolak ›</a><a class="pill d" data-goto="jadual">Mod ikut lokasi ›</a><a class="pill d" data-goto="sheet">Kad ringkas ›</a></div>'
    '<div class="foot">Trip Perlis 2026 · 25–27 Dis · Perlis dan Kedah</div>', 'cover')))

# setup
pages.append(('setup', doc(
    top('Setup', orc=True) +
    '<h1>Sebelum Bertolak</h1><p class="lead">Buat semua ini di rumah, malam sebelum trip. Di lokasi, anda cuma perlu tukar mod.</p>'
    '<h3>Senarai semak</h3><ul class="check">'
    '<li>Cas bateri kamera penuh. Bawa bateri spare dan powerbank dengan kabel USB-C.</li>'
    '<li>Kad microSD UHS-I V30 atau lebih laju, sekurang-kurangnya 128GB.</li>'
    '<li>Format kad dalam kamera (bukan di laptop).</li>'
    '<li>Kemas kini firmware kamera melalui app Insta360, dan pastikan app sudah dipasangkan dengan kamera.</li>'
    '<li>Lap kanta dan skrin. Bawa kain microfiber.</li>'
    '<li>Uji tripod mini, tongkat selfie dan tali pergelangan dengan mount magnet kamera.</li>'
    '</ul>'
    '<h3>Setting asas</h3><div class="set">'
    '<div><b>Resolusi default</b><span>4K 16:9 · 30fps</span></div>'
    '<div><b>Untuk Reels / TikTok</b><span>4K 4:3 atau FreeFrame</span></div>'
    '<div><b>Stabilization</b><span>FlowState hidup</span></div>'
    '<div><b>Warna</b><span>Standard (Vivid jika terus post)</span></div>'
    '<div><b>Audio</b><span>Wind Reduction di luar</span></div>'
    '<div><b>Encoding</b><span>H.264 (paling serasi)</span></div>'
    '</div>'
    '<div class="warn">Ruang kad: video 4K pada bitrate tinggi boleh guna sekitar 1GB seminit. Rakam klip pendek, '
    'dan backup ke telefon setiap malam supaya kad tak penuh di tengah trip.</div>'
    '<h3>Telefon atau Insta360?</h3><div class="two">'
    '<div class="box"><h4>Guna telefon</h4><p>Angle 1–8 dari guide telefon, foto keluarga, rakaman cepat untuk WhatsApp.</p></div>'
    '<div class="box"><h4>Guna Insta360 Ace</h4><p>Slow motion, timelapse atas tripod, sunset dengan HDR, malam, perjalanan, dan bila tangan basah atau dekat air.</p></div>'
    '</div>', 'setup')))

# jadual
leg = ''.join(f'<div class="lg">{badge(m["i"])}{m["name"]}</div>' for m in MODES)
rows = ''
for dname, locs in DAYS:
    rows += f'<div class="day">{dname}</div>'
    for (nm, tm, ms, mount, setting, tip, ang) in locs:
        chips = ''.join(f'<a class="m" data-goto="mode-{k}">{badge(MI[k]["i"])}{MI[k]["name"]}</a>' for k in ms)
        rows += f'<div class="row"><div><a class="loc" data-goto="{slug(nm)}">{nm}</a><span class="t">{tm} · {mount}</span></div><div class="ms">{chips}</div></div>'
pages.append(('jadual', doc(
    top('Jadual lokasi', orc=True) +
    '<h1>Mod Ikut Lokasi</h1><p class="lead">Mod pertama paling diutamakan. Tekan nama lokasi untuk setting penuh, atau tekan mod untuk cara guna.</p>'
    f'<div class="legend">{leg}</div>{rows}'
    '<div class="foot" style="font-size:18px">Masa ikut aturcara tentatif. Semak semula jadual kumpulan sebelum bergerak.</div>', 'jadual')))

# mode cards
for m in MODES:
    stp = ''.join(f'<li><span class="n">{j+1}</span><span>{s}</span></li>' for j, s in enumerate(m['steps']))
    st = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in m['settings'])
    locs = ''.join(f'<a class="pill" data-goto="{slug(l)}">{l}</a>' for l in m['locs'])
    ang = ''.join(f'<span class="pill">{a} · {PHONE_ANGLES[a]}</span>' for a in m['angles'])
    dots = ''.join(f'<span class="{"on" if j == m["i"] else ""}"></span>' for j in range(1, 9))
    pages.append((f'mode-{m["k"]}', doc(
        top(f'Mod {m["i"]:02d} / 08') +
        f'<div class="hero">{ART[m["k"]]}<div class="pos"><b>Setting cepat</b><div class="v">{m["tag"]}</div></div></div>'
        f'<h1>{m["name"]}</h1><p class="lead">{m["lead"]}</p>'
        f'<div class="note"><b style="color:#14201e">Bila guna:</b> {m["when"]}</div>'
        f'<h3>Setting</h3><div class="set">{st}</div>'
        f'<h3>Cara buat</h3><ol class="steps">{stp}</ol>'
        f'<div class="warn">{m["warn"]}</div>'
        f'<h3>Padan dengan angle telefon</h3><div class="pills">{ang}</div>'
        f'<h3>Guna di lokasi ini</h3><div class="pills">{locs}</div>'
        f'<div class="cardrow"><span>Label klip: Ace · {m["name"]} · lokasi</span><span class="dots">{dots}</span></div>',
        f'mode-{m["k"]}')))

# location pages: one per day
for dname, locs in DAYS:
    body = top(dname, back=('jadual', '‹ Jadual lokasi'))
    body += f'<h1>{dname.split(" · ")[0].title()}: {dname.split(" · ")[1].title()}</h1><p class="lead">Mod, setting dan mount untuk setiap lokasi. Mod pertama paling diutamakan.</p>'
    for (nm, tm, ms, mount, setting, tip, ang) in locs:
        chips = ''.join(f'<a class="mp{" first" if j == 0 else ""}" data-goto="mode-{k}">{badge(MI[k]["i"])}{MI[k]["name"]}</a>' for j, k in enumerate(ms))
        body += (f'<div class="lp" id="{slug(nm)}" data-anchor="{slug(nm)}"><div class="hd"><span class="nm">{nm}</span><span class="tm">{tm}</span></div>'
                 f'<div class="ms">{chips}</div>'
                 f'<div class="kv"><b>Setting</b><span>{setting}</span><b>Mount</b><span>{mount}</span><b>Tip</b><span>{tip}</span></div>'
                 f'<div class="ang">Angle telefon untuk lokasi ini: {" · ".join(f"{a} {PHONE_ANGLES[a]}" for a in ang)}</div></div>')
    pid = 'day-' + dname.split(' ')[1]
    pages.append((pid, doc(body, pid)))

# mounts & care
pages.append(('mount', doc(
    top('Aksesori & penjagaan') +
    '<h1>Mount dan Penjagaan</h1><p class="lead">Guna apa yang ada. Kalau tiada aksesori, letak kamera atas beg, pagar atau batu.</p>'
    '<h3>Mount</h3><div class="two">'
    '<div class="box"><h4>Tripod mini</h4><p>Timelapse, shot keluarga yang anda sendiri masuk dalam frame, dan low angle dari paras tanah (angle 5).</p></div>'
    '<div class="box"><h4>Tongkat selfie</h4><p>Shot berkumpulan dari atas, dan top-down di meja makan (angle 6) tanpa berdiri atas kerusi.</p></div>'
    '<div class="box"><h4>Skrin flip ke depan</h4><p>Nampak diri sendiri semasa vlog atau shot keluarga. Pastikan semua kepala masuk frame.</p></div>'
    '<div class="box"><h4>Tali pergelangan</h4><p>Wajib di jeti, perahu dan kawasan sesak. Kamera kecil mudah terlepas.</p></div>'
    '</div>'
    '<h3>Cuaca, air dan bateri</h3><div class="two">'
    '<div class="box"><h4>Panas</h4><p>Perlis panas waktu tengah hari. Rakam klip pendek, simpan kamera di tempat teduh antara shot.</p></div>'
    '<div class="box"><h4>Air</h4><p>Kalis air hingga 10m tanpa casing. Pastikan penutup bateri tertutup rapat. Jangan cas ketika basah.</p></div>'
    '<div class="box"><h4>Bateri</h4><p>Timelapse dan Pre-recording cepat habiskan bateri. Tukar bateri spare sebelum sunset.</p></div>'
    '<div class="box"><h4>Kanta</h4><p>Cap jari dan kabus buat video kabur. Lap kanta sebelum setiap lokasi.</p></div>'
    '</div>'
    '<h3>Setiap malam</h3><ol class="steps">'
    '<li><span class="n">1</span><span>Pindah klip terbaik ke telefon melalui app Insta360.</span></li>'
    '<li><span class="n">2</span><span>Cas bateri kamera, bateri spare dan powerbank.</span></li>'
    '<li><span class="n">3</span><span>Padam klip gagal supaya kad ada ruang untuk esok.</span></li>'
    '</ol>', 'mount')))

# cheat sheet
rows = ''.join(f'<tr><td>{badge(m["i"])}</td><td class="mn">{m["name"]}</td><td class="st">{m["tag"]}</td><td>{m["short"]}</td></tr>' for m in MODES)
pages.append(('sheet', doc(
    top('Kad ringkas', orc=True) +
    '<h1>Kad Ringkas</h1><p class="lead">Screenshot halaman ini. Cukup untuk ingat setting di lokasi.</p>'
    f'<table class="sheet">{rows}</table>'
    '<h3>Peraturan mudah</h3><ol class="steps">'
    '<li><span class="n">1</span><span>Ragu-ragu? Video 4K 30fps.</span></li>'
    '<li><span class="n">2</span><span>Matahari dalam frame? Active HDR. Nak silhouette? Video biasa, EV -1.0.</span></li>'
    '<li><span class="n">3</span><span>Gelap? PureVideo, kamera statik. Jangan Slow Motion.</span></li>'
    '<li><span class="n">4</span><span>Nak post di Reels? 4K 4:3 atau FreeFrame.</span></li>'
    '<li><span class="n">5</span><span>Klip 10–20 saat. Satu idea, satu klip.</span></li>'
    '</ol>'
    '<p class="small" style="margin-top:30px">Setting berdasarkan spesifikasi rasmi Insta360 Ace (2023). Nama menu mungkin berbeza sedikit ikut versi firmware.</p>', 'sheet')))

order = [p[0] for p in pages]
for i, (pid, h) in enumerate(pages):
    open(os.path.join(OUT, f'{i:02d}_{pid}.html'), 'w').write(h)
json.dump(order, open(os.path.join(OUT, 'order.json'), 'w'))
print(len(pages), 'pages')

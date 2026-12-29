"""Gred "hijau alpine" adaptif.

Setiap klip diukur dahulu (langit, bukit, hijau, hitam, putih), kemudian SATU jadual warna (LUT) tetap
dibuat untuk klip itu. Sebab itu klip mendung, cerah, HDR dan SDR jadi sekata, dan warna tidak berkelip.
Pilihan `opsyen` (semua tidak wajib) diterangkan dalam references/pembetulan.md.
"""
import cv2, numpy as np
from scipy.interpolate import PchipInterpolator as PC

def sm(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def lab(rgb): return cv2.cvtColor(np.asarray(rgb, np.float32).reshape(-1, 1, 3), cv2.COLOR_RGB2LAB).reshape(-1, 3)

def ukur(bingkai):
    """bingkai: senarai imej RGB uint8 480x270 daripada klip yang sama."""
    P = np.concatenate([lab(f / 255.) for f in bingkai]); y = np.tile(np.repeat(np.linspace(0, 1, 270), 480), len(bingkai))
    L, C, h = P[:, 0], np.hypot(P[:, 1], P[:, 2]), np.degrees(np.arctan2(P[:, 2], P[:, 1])) % 360
    M = dict(sky=(L > 62) & (y < .6) & ((C < 13) | ((h > 200) & (h < 300) & (L > 66))),
             hill=(L < 48) & (L > 8) & (C < 17) & (y > .12) & (y < .62),
             green=(h > 96) & (h < 178) & (C > 16) & (L > 14))
    S = {'p1': np.percentile(L, 1), 'p99': np.percentile(L, 99.3)}
    for k, m in M.items(): S[k] = (float(m.mean()), np.median(P[m], 0) if m.sum() > 200 else None)
    return S

# warna neutral sasaran mengikut kecerahan: bayang hijau-gelap, langit kelabu-hijau lembut
NL = [0, 8, 16, 24, 34, 44, 54, 64, 72, 80, 100]
NA = [0, -1.5, -4, -6, -6, -6.5, -8, -8, -5.5, -3.5, -2.5]
NB = [0, 1.5, 2, 1.5, 2.5, 2, 2.5, 4, 5.5, 6.5, 6]

def gred(rgb, S, o=None):
    """rgb 0..1 (N,3) -> rgb 0..1 (N,3)"""
    o = o or {}; P = lab(rgb); L, a, b = P.T; C = np.hypot(a, b); h = np.degrees(np.arctan2(b, a)) % 360
    if o.get('baiki_kulit'):                                   # kulit jadi ungu di tempat teduh: pulangkan ke rona kulit
        hw = ((h + 180) % 360) - 180; m = sm(hw, -75, -45) * (1 - sm(hw, 30, 45)) * sm(C, 2.5, 7)
        h = (hw + (42 - hw) * o['baiki_kulit'] * m) % 360; a, b = C * np.cos(np.radians(h)), C * np.sin(np.radians(h))
    fs, ms = S['sky']; fh, mh = S['hill']; fg, mg = S['green']; hi = max(S['p99'], 70)
    # 1) lengkung kecerahan: hitam pekat, bukit gelap, langit diturunkan ke ~67
    X = [0, max(S['p1'], 2)]; Y = [1.5, float(np.clip(S['p1'] * .4, 3, 6))]; hl = mh[0] if mh is not None and fh > .03 else None
    if hl and hl > X[-1] + 5: X.append(hl); Y.append(max(float(np.clip(21, hl - 10, hl + 1)), Y[-1] + 4))
    ada = ms is not None and fs > .06; top = ms[0] if ada else hi - 3; yt = 67 if ada else 68
    if top > X[-1] + 24:
        m = X[-1] + .5 * (top - X[-1]); X.append(m); Y.append(Y[-1] + .43 * (yt - Y[-1])); X.append(top); Y.append(yt)
    if hi > X[-1] + 2: X.append(hi); Y.append(min(Y[-1] + max(3, 1.5 * (hi - X[-2])), 81))
    if X[-1] < 100: X.append(100.5); Y.append(max(80, Y[-1] + 1))
    L1 = PC(X, Y)(np.clip(L, 0, 100)); gl0 = o.get('hijau_min_cerah', 0)
    # 2) topeng: tumbuhan, warna hangat (kulit/kayu/merah), rumput kering, baju biru
    g = sm(h, 80, 102) * (1 - sm(h, 172, 196)) * sm(C, 7, 18) * sm(L, gl0 - .01, gl0 * 1.4 + .01)
    w = ((1 - sm(h, 72, 92)) + sm(h, 335, 352)).clip(0, 1) * sm(C, 9, 22)
    k = ((1 - sm(h, 70, 90)) + sm(h, 325, 345)).clip(0, 1) * sm(C, 3, 12) * np.maximum(1 - sm(L, 58, 70), sm(h, 8, 20) * (1 - sm(h, 70, 82)) * sm(C, 3.5, 8))
    w = np.maximum(w, k); kk = 0
    if o.get('kain_krim'): kk = ((1 - sm(h, 84, 104)) + sm(h, 320, 340)).clip(0, 1) * sm(C, 1.5, 4) * (1 - sm(C, 17, 25)) * sm(L, 48, 62) * (1 - g); w = np.maximum(w, kk)   # kain krim/putih besar: satu warna, tak bertompok
    kt = 0
    if o.get('kulit_terang'):                                   # kulit kena cahaya kuat: peralihan lembut ikut kehangatan, bukan tompok kelabu
        ht = sm(L, 66, 80) * (1 - sm(C, 18, 28)) * (1 - g); kt = ht * sm(.75 * a + .66 * b, .5, 9) * sm(a, -2.5, 1.5); w = w * (1 - ht) + kt
    kering = sm(h, 66, 84) * (1 - sm(h, 125, 150)) * sm(C, 10, 15) * (1 - g) * (1 - sm(L, 40, 55))
    kb = o.get('kekal_biru'); u = sm(h, 215, 240) * (1 - sm(h, 295, 315)) * (sm(C, 8, 18) if kb else sm(C, 16, 32)) * (1 - sm(L, *((84, 94) if kb else (54, 68))))
    jp = {None: 0, False: 0, 'kereta': 1, 'awan': 2, 'teduh': 3}[o.get('tanah')]; e = 0
    if jp:                                                      # babak jalan tanah: satu warna tanah sekata, bukan jingga bertompok
        e = ((1 - sm(h, 84, 100)) + sm(h, 335, 352)).clip(0, 1) * sm(C, 2.5, 6.5) * (1 - sm(L, 72, 84)) * (1 - g) * (1 - sm(C, 24, 36) * (1 - sm(((h + 90) % 360) - 90, 44, 56)))
        if jp == 2: e = e * sm(L, 24, 36) * (1 - sm(L, 58, 68))
        w = np.maximum(w, e); kering = kering * 0; u = np.maximum(u, sm(h, 225, 245) * (1 - sm(h, 295, 315)) * sm(C, 7, 14) * (1 - sm(L, 54, 64)))
    n = (1 - g) * (1 - .92 * w) * (1 - .8 * u) * (1 - .6 * kering)
    # 3) hijau klip ini sendiri dialihkan ke hijau sasaran (rona ~123, cerah 31-39)
    if mg is not None and fg > .02: gh = np.degrees(np.arctan2(mg[2], mg[1])) % 360; gc = np.hypot(mg[1], mg[2]); gl = float(PC(X, Y)(mg[0]))
    else: gh, gc, gl = 122, 36, 34
    T = 29. if jp == 3 else 30. if jp else float(np.clip(33.5 + .20 * (gl - 31), 31, 39)); kc = np.clip(31 / gc, .52, 1.18)
    h2 = np.clip(123 + o.get('alih_hijau', 0) + (h - gh) * .55, 100, 146); C2 = np.minimum(C * kc, 25 + .35 * C * kc) * (.55 + .45 * sm(L1, 5, 24)) * (.82 if jp == 3 else 1)
    L2 = np.clip(L1 + (T - gl) * sm(L1, 2, gl) + (L1 - gl) * (.55 if jp else .10) * sm(L1, 8, 26), 0, 70)
    ga, gb = C2 * np.cos(np.radians(h2)), C2 * np.sin(np.radians(h2)); na, nb = np.interp(L1, NL, NA), np.interp(L1, NL, NB); d = .42
    if jp == 1: q = 1 - .45 * (1 - sm(L, 66, 82)) * sm(L, 24, 40); na, nb = na * q, nb * q
    oa = g * ga + (1 - g) * (a * (d * n + .88 * (1 - n)) + na * (n + .12 * (1 - n))); ob = g * gb + (1 - g) * (b * (d * n + .88 * (1 - n)) + nb * n + 1. * (1 - n))
    if jp:
        hw = ((h + 90) % 360) - 90; h3 = np.radians(np.clip(74 + (hw - 58) * .6, 58, 98) - 14 * sm(C, 17, 24) * (1 - sm(hw, 58, 66))); C3 = np.minimum(C * .88 + 1, 8.5 + .33 * C)
        oa = (1 - e) * oa + e * C3 * np.cos(h3); ob = (1 - e) * ob + e * C3 * np.sin(h3); oa, ob = oa - 1.5 * u, ob - 3 * u
    # 4) kulit simpan sebahagian cahaya asal dan sedikit hangat
    sk = sm(h, 12, 26) * (1 - sm(h, 68, 82)) * sm(C, 5, 11) * sm(L, 18, 34) * (1 - g) * (1 - kk)
    if o.get('kulit_terang'): sk = sk * (1 - ht) + kt
    LL = g * L2 + (1 - g) * (L1 + sk * .38 * np.maximum(L - L1, 0)); LL = LL + o.get('angkat_bayang', 0) * sm(LL, 6, 22) * (1 - sm(LL, 48, 72))
    f = sk * (1 - sm(C, 14, 24)); oa = oa + 1.5 * f; ob = ob + 4.5 * f
    z = np.stack([LL, oa, ob], -1).astype(np.float32)
    return np.clip(cv2.cvtColor(z.reshape(-1, 1, 3), cv2.COLOR_LAB2RGB).reshape(-1, 3), 0, 1)

def tulis_lut(laluan, S, o=None, n=49):
    v = np.linspace(0, 1, n); B, G, R = np.meshgrid(v, v, v, indexing='ij'); c = gred(np.stack([R, G, B], -1).reshape(-1, 3), S, o)
    with open(laluan, 'w') as f: f.write(f'LUT_3D_SIZE {n}\n'); np.savetxt(f, c, fmt='%.5f')

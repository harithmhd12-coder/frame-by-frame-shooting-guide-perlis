# Frame-by-frame shooting guide: Perlis

Guide angle shooting untuk trip Perlis, dan semua kerja edit video daripada trip tu.

| Folder | Isi |
|---|---|
| `guide-insta360-ace/` | Guide 8 mod Insta360 Ace: PDF siap dan skrip yang membinanya |
| `guide-telefon/` | Skrip yang masukkan frame rujukan ke dalam guide angle telefon (8 angle) |
| `skill/edit-video-storytelling/` | Skill edit video storytelling dan `kit.py`, alat potong, caption dan render |
| `video/` | Susunan potongan dan caption untuk setiap video, ikut turutan dibuat |
| `fonts/` | Gloock dan Inter untuk siri Memori Perlis |

## Bina guide Insta360 Ace

Perlu Python dengan `pymupdf`, Node dengan `playwright`, dan font Inter.

```
cd guide-insta360-ace
python3 gen.py
node render.js "$PWD/html"
python3 merge.py "Guide Insta360 Ace - Trip Perlis.pdf"
```

## Edit video

Video 10 hingga 22 guna `kit.py`. Letak footage dalam `src/` di folder video, kemudian:

```
KIT="python3 -I skill/edit-video-storytelling/scripts/kit.py"
V="$PWD/video/22-memori-perlis-v10"
mkdir -p "$V"/{src,seg,chk,txt}
$KIT cut "$V"
$KIT check "$V"
$KIT final "$V" "$PWD/Memori Perlis v10"
```

Video 20 hingga 22 ada peta miniatur dengan bas yang bergerak antara lokasi. Skripnya dalam `video/22-memori-perlis-v10/peta/` (perlu Blender `bpy` 4.5, `numpy`, `opencv`). Peta tu ilustrasi, bukan ikut skala. Folder kerja ditetapkan dengan `PETA_KERJA`, folder repo dengan `REPO`:

1. `tex.py 200` (tanah, air, jalan), `scene.py map` (peta besar), `scene.py bus` dan `scene.py cloud`, kemudian salin `peta.png` ke `peta_v8.png` dan jalankan `papan.py` (papan Nurmz Selera Kampung dan Tasik Timah Tasoh)
2. `foto.py` ambil gambar pertama dan terakhir setiap lokasi, `akhirfoto.py` gambar penutup, `bunyi.py` bunyi dalam bas
3. `peta.py <lokasi> <fail.mp4>` buat satu perjalanan, letak hasilnya dalam `src/`

Video 01 hingga 09 dibuat sebelum kit ada. Skripnya disimpan sebagai rujukan dan belum diuji semula dari repo ni.

## Tak ada dalam repo ni

Repo ni public, jadi benda berikut sengaja ditinggalkan:

- Footage mentah dan video siap
- Guide telefon versi PDF dan frame rujukannya, sebab ada screenshot reel orang lain
- Transkrip perbualan dan ID fail Google Drive
- Nama orang: footer guide Ace dan satu caption dalam video 04 (`NAMA`) dah diubah

---
name: edit-video-storytelling
description: Edit footage mentah jadi video storytelling pendek gaya handwriting, playful, bahasa Melayu pasar, dengan warna dan audio asal. Guna skill ini setiap kali pengguna bagi link Google Drive atau klip video dan minta edit, contohnya "next video", "edit footage ni", "buat video pulak", "susun storytelling", "letak typography/caption", "buat hook/clickbait", atau minta ubah caption, tukar scene atau buat versi lain bagi video yang dah siap, walaupun gaya tak disebut. Bukan untuk jana video AI, dan bukan untuk edit cinematic atau color grading.
---

# Edit video storytelling (gaya handwriting)

Pengguna bagi footage, kau balas dengan video siap. Dia nak penonton terhibur dan tengok sampai habis. Kerja kau ialah cari **cerita** dalam klip rawak, bukan sekadar sambung klip dan letak label.

Balas dalam bahasa Melayu santai. Bila dia bagi link sahaja ("next video <link>"), terus buat sampai siap. Jangan tanya soalan yang boleh kau putuskan sendiri. Bagi kemas kini pendek bila ada penemuan, contohnya idea cerita dah jumpa.

## Gaya tetap

Ini datang daripada teguran pengguna sendiri pada video-video sebelum ini. Ikut melainkan dia minta lain.

| Perkara | Peraturan | Kenapa |
|---|---|---|
| Warna | Tak grading langsung. Klip HDR telefon ditukar ke biasa (skrip buat sendiri) | "grading tak payah kacau, biarkan dia raw" |
| Audio | Kekalkan audio asal klip. Jangan tambah muzik atau sfx kecuali dia minta. Kalau minta, guna `MUZIK` dan lagu yang berlesen bebas guna sahaja | Dia selalu letak muzik sendiri |
| Tulisan | Handwriting sahaja, putih dan kuning, ditulis dari kiri ke kanan | "Tema dia handwriting" |
| Nada | Playful, mengusik, bersahaja. Bukan sentimental, bukan kata-kata hikmah | Ending "yang luka pun boleh tumbuh balik" ditolak: "Cringe do" |
| Potongan | Hard cut, kelajuan normal, penuh 16:9. Tiada bar hitam, slow motion atau transition | Versi cinematic ditolak: "kekal storytelling macam biasa" |
| Dialog | Kalau klip ada orang bercakap, guna banyak dan tulis dialognya | "nak banyak scene sebab ada cakap-cakap" |
| Cerita | Berdiri sendiri. Jangan sambung lawak video lain kecuali diminta | Dia pernah minta versi yang tak bersambung |
| Isi | Cerita tentang apa yang berlaku, bukan tentang proses shooting, kecuali memang itu temanya | "bukan pasal cut scene lagi" |

Bila dia bagi ayat sendiri, pakai **tepat seperti ditulis**, termasuk ejaan dan emoji. Baca [references/gaya.md](references/gaya.md) sebelum tulis cerita dan caption: ada bentuk cerita, contoh caption yang dia terima, dan yang dia tolak.

## Langkah kerja

Semua kerja teknikal guna satu skrip. `KIT` = `python3 -I <folder skill>/scripts/kit.py`. Buat folder projek di ruang sementara; simpan video siap di folder yang pengguna boleh buka.

Perlu: ffmpeg (ada `zscale`), Python dengan Pillow dan numpy, font Noto Color Emoji, `faster-whisper` untuk dialog. Pasang yang tiada.

### 1. Ambil klip
`KIT new P`, kemudian muat turun ke `P/src/`. Untuk folder Google Drive, senaraikan fail dengan alat Drive (cari ikut folder induk), dan ambil fail yang dikongsi dengan pautan:
```
curl -sSL --retry 3 -o P/src/NAMA "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"
```
Banding saiz setiap fail dengan saiz di Drive. Fail kecil yang bermula dengan `<html` maksudnya pautan belum dikongsi. Jangan ubah atau padam apa-apa di Drive.

### 2. Kenal klip
`KIT look P`, lihat semua `chk/clips*.jpg`. Untuk klip panjang atau yang menarik, tengok dekat: `KIT look P klip.mp4:10:20`. Banyak lawak tersorok dalam 2–3 saat di tengah klip panjang: reaksi muka, orang lalu, benda jatuh.

### 3. Dengar dialog
`KIT hear P a klip:0:12 klip2:3:9` (nama klip tanpa `.mp4`), kemudian sekali lagi dengan `--big` ke fail lain. Bandingkan:
- Dua-dua model setuju: boleh tulis sebagai dialog.
- Berbeza: tulis hanya kalau maksudnya jelas, dan minta pengguna sahkan di hujung.
- "Terima kasih kerana menonton", "Selamat menikmati" dan seumpamanya ialah rekaan model bila tiada orang bercakap. Abaikan.

Dengar juga gangguan: lagu latar (risiko copyright), ceramah atau suara orang lain.

### 4. Cari cerita
Pilih satu idea yang boleh disebut dalam satu ayat, dengan masalah dan penutup yang kelakar. Contoh: *nak tumpang kereta kat sawah, penat-penat dapat, last-last jalan kaki jugak*. Kemudian susun:

- **0–3 s, hook:** janji atau soalan yang buat orang tertanya ("JANGAN jalan kaki kat sawah ni"). Hook mesti dibayar dalam video, bukan tipu.
- **Tajuk** 2–3 s, kemudian perkenalan ringkas.
- **Tengah:** keadaan makin teruk atau makin pelik. Tukar shot setiap 2–5 s.
- **Penutup:** kaitkan balik dengan hook, akhiri dengan satu punchline.

Panjang biasa 60–95 s. Klip boleh disusun ikut cerita, tak perlu ikut masa sebenar.

### 5. Potong
Isi `SHOTS` dalam `P/project.py` (contoh dan penerangan ada dalam fail itu), jalankan `KIT cut P`, lihat `chk/timeline.jpg`. Pastikan cerita difahami **tanpa** caption dahulu. Lepas ubah satu shot sahaja: `KIT cut P namashot`.

Kalau audio satu shot mengganggu cerita, ambil bunyi dari bahagian senyap klip yang sama melalui `AUD`, dan beritahu pengguna shot mana.

### 6. Tulis caption
Isi `captions(T)`. `tx` tulisan tangan, `q` dialog sebenar dengan tanda petik, `emo` emoji, `arrow`/`under` untuk tunjuk sesuatu. Petik hanya untuk kata-kata yang betul-betul disebut; ayat rekaan guna `tx` tanpa petik.

- 2–5 patah perkataan sebaris. Baris biasa putih, perkataan kunci HURUF BESAR kuning. Saiz 120–240.
- Punchline muncul lambat sedikit (0.5–1.5 s) selepas ayat pembuka.
- Caption cuma bercakap tentang apa yang nampak pada saat itu.

`KIT check P` memberi amaran bila tulisan terkeluar frame, bertindih, terlalu singkat, atau huruf tiada dalam font. Ia **tak** kenal muka. Jadi lihat semua `chk/captions*.jpg` dan alihkan tulisan dari muka, badan dan benda yang sedang dilawakkan. Orang bergerak, jadi semak kedua-dua gambar bagi setiap shot.

### 7. Siapkan
`KIT final P "/folder/Tajuk Video"` menghasilkan fail penuh dan `- share.mp4`, dan menguji kedua-duanya. Video 90 s ambil masa beberapa minit, jadi beri had masa panjang atau jalankan di latar. Semua mesti `PASS`. Lihat `chk/final.jpg` sekali lagi dari mula sampai habis.

Untuk pembetulan, simpan sebagai `v2`, `v3`; jangan tindih versi lama. Ubah hanya apa yang diminta.

### Warna dan bunyi (pilihan, dalam `project.py`)

Warna asal dikekalkan kecuali pengguna minta gred.

- `GRED=True`: gred hijau alpine daripada skill `poskad-hijau`, satu jadual tetap bagi setiap shot. Perlu `numpy scipy opencv-python-headless`.
- `LOG={'fail.mp4'}`: rakaman log (kelabu, pudar) ditukar ke warna biasa dahulu, kemudian digred.
- `GRED='alpen'`: gred sinematik gelap dan hangat (langit biru teal, rumput dan kulit keemasan, daun hijau tua, tepi gelap sikit). `GRED=True` pula gred hijau.
- `GRED_OPT={'shot':{'angkat_bayang':6}}`: pembetulan bagi satu shot; `'terang':1.3` mencerahkan muka dalam shot log; `'kulit_terang':True` bila muka atau tangan yang kena matahari terik jadi tompok kelabu-hijau; `'langit_rata':True` bila langit mendung nampak berjalur.
- `EKOR={'*':.22}`: hujung perkataan di setiap potongan disambung sikit (saat) bawah shot berikutnya, supaya perkataan tak terputus. Nama shot boleh diberi nilai sendiri.
- `HENTI={'shot':2.66}`: bunyi shot tu dipudarkan pada saat ke-2.66, bila ayat baru bermula betul-betul sebelum potongan.
- `SIAP={'peta_mula.mp4'}`: fail yang dah siap warnanya, contohnya animasi peta. Tak digred lagi.
- `MUZIK={'shot':('muzik/lagu.mp3',0)}` (perlu `EKOR`): lagu latar dari shot tu sampai lagu seterusnya, bermula dari saat yang diberi. Muzik turun sendiri bila ada orang bercakap dan naik semula lepas tu. `MUZIK_DIAM=('shot',)`: tempat tu dah ada lagu sendiri. `MUZIK_OPT={'buka':1.5,'cakap':-16,'latar':-4}`: tahap dalam dB berbanding suara (`'vad':False`: ikut teks dalam tanda petikan sahaja, untuk teaser pendek). Semak lesen lagu sebelum guna.
- Sebelum hantar, semak setiap potongan: ada orang tengah bercakap di permulaan atau penghujung? Panjangkan shot sampai habis ayat dulu, `EKOR` cuma untuk baki bunyi.
- `GAIN={'shot':8}`: kuat atau perlahankan bunyi satu shot dalam dB, supaya orang bercakap jelas dan angin atau enjin tak menenggelamkan.

### 8. Hantar
Hantar fail `- share.mp4`. Tulis mesej pendek:
1. Tajuk, panjang, dan jalan cerita ikut babak.
2. Dialog yang kau tak pasti, dengan masanya, supaya dia boleh dengar dan betulkan.
3. Apa yang kau ubah pada audio, kalau ada.
4. Nombor plat, nombor telefon atau watermark yang nampak jelas: tawarkan blur.
5. Nyata terus terang kalau kau belum dengar audio atau tengok video bergerak.

## Jaga orang dalam video
Jangan teka hubungan atau nama orang. Guna panggilan neutral atau lucu ("Penumpang VIP", "Tukang POSE"). Usik situasi, bukan rupa badan. Jangan ubah muka atau badan orang. Jangan dakwa fakta tentang tempat (jarak, sejarah) kecuali disebut dalam klip atau sudah disemak.

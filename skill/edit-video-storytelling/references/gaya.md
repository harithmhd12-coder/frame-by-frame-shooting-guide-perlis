# Gaya cerita dan caption

Isi: bentuk cerita · hook · suara caption · ending · apa yang ditolak · susun atur tulisan

## Bentuk cerita yang menjadi

Pilih yang paling sesuai dengan footage. Jangan paksa.

| Bentuk | Bila sesuai | Contoh rangka |
|---|---|---|
| Juri garang | Ada orang makan atau cuba benda | Food critic paling garang → periksa tekstur → REJECT! → cubaan kedua → Nah, sedap! → rating |
| Cari A, dapat B | Misi tak jadi | Cari ikan → dapat KUCING?! → masih KUMPAU 🤣 |
| Plan A, B, C | Sampai tempat, benda tak ada | Nak tengok laut → LAH. Air surut! → Plan B → Plan C: MAKAN. |
| Stop demi stop | Jalan-jalan, banyak lokasi | Stop 1: SAWAH → Stop 2: BUKIT BATU → Eh jap... bukit ke ISTANA? |
| Watak-watak | Ramai orang dalam satu perjalanan | Abang driver: serius, jangan main → Penumpang VIP → Tukang POSE |
| Reporter | Banyak dialog atau orang bercakap dengan kamera | Reporter bertugas... → dialog sebenar → PADAHAL PERLIS |
| Kejap je, konon | Benda ringkas jadi lama | aku shoot KEJAP je → 0:44 → 0:56 → 1:28 ANGLE APA LAGI?! |
| Pusing balik ke mula | Penutup sama dengan pembuka | JANGAN jalan kaki → cari kereta → last-last JALAN KAKI JUGAK |

## Hook (3 saat pertama)
- Larangan dengan sebab bodoh: "JANGAN jalan kaki kat sawah ni... sebab JAUH GILA 😭"
- Soalan pelik: "Kenapa benda ni KEJAR kami?!"
- Tersalah sangka: "Ingat ni GRAND CANYON? ni PERLIS la"
- Muka dulu, sebab kemudian: "Muka bila LAUT HILANG"
- Janji yang memang gagal: "1 scene je. KONON."

Ambil shot paling pelik atau paling bergerak sebagai pembuka, walaupun berlaku di tengah hari.

## Suara caption
Macam kawan yang mengusik sambil tengok video sama-sama. Pendek, ejaan cakap: *kat, je, dah, tak, pulak, jugak, konon, last-last, eh jap, takpe, sikit*.

Contoh daripada video yang siap:
- "Ni sikit?" · "mencurigakan." · "nah, ambil balik"
- "Mana pulau?" "Tu, sana." "(ikan? entah.)"
- "Kelajuan: ikut mood" · "aircond kampung, FREE" · "selfie: WAJIB"
- "tengok cermin... MASIH SERIUS" · "bincang LAMA"
- "Tumpang orang... AKU pulak DRIVE 🤣"
- "Kiri: PADI" "Kanan: PADI" "Depan: PADI JUGAK" "Eh, ada POKOK!"

Ayat yang pengguna tulis sendiri (tiru rentaknya): "Ok, esok start keje penoreh" · "Healing dulu layan tasik" · "masih KUMPAU 🤣" · "sambung mancing kat laut belakang hotel lah" · "nanti air dah pasang kita datang lagi".

Teknik yang selalu jadi:
- **Tiga kali, kali ketiga pecah:** Kiri, Kanan, Depan.
- **Label serius untuk benda remeh:** "Rating biskut:", "Misi hari ni:".
- **Lawan gambar:** caption cakap "KEJAP", gambar tunjuk lama.
- **Jeda:** ayat pertama gantung dengan "...", jawapan muncul selepas potongan.

## Ending
Akhiri dengan langkah seterusnya yang selamba atau lawak yang pusing balik ke hook: "Esok naik MOTOR", "esok sambung TAKE 5". Shot tangan tutup kamera, orang jalan pergi atau kereta hilang di jalan memang bagus untuk penutup.

## Yang ditolak
- Ending sentimental atau pengajaran hidup.
- Vibes cinematic: bar hitam, slow motion, ayat puitis.
- Perkataan pejabat seperti "mesyuarat"; gelaran yang rasa dibuat-buat seperti "geng sokongan"; papan skor di hujung.
- Soalan umum kepada penonton sebagai penutup, bila ada punchline yang lebih baik.
- Lagu latar orang lain yang kuat dalam klip. Pernah diganti dengan bunyi burung sawah.

## Susun atur tulisan
- Kawasan selamat: x 20–1900, y 8–1060 pada frame 1920x1080. Langit, jalan dan padang kosong ialah tempat terbaik.
- Pada saiz 200, huruf kecil lebih kurang 75 piksel dan HURUF BESAR lebih kurang 100 piksel setiap satu. Tajuk 14 huruf pada saiz 240 hampir penuh satu baris.
- Letak emoji guna nilai yang dipulangkan `tx`: `x=tx(...); emo('🤣', x+40, ...)`.
- Orang berjalan menjauhi kamera: mula caption lepas badan mereka mengecil, atau letak di sebelah.
- Shot dekat muka: tulis di sisi, 2–3 baris pendek bertingkat.
- Klip menegak (1080x1920): potong `(0, y, 1080, 608)` dan pilih `y` supaya kepala tak terpotong.
- Zoom sehingga 2x masih elok untuk orang yang jauh; lebih daripada itu mula kabur.
- Gambar HEIC perlu ditukar ke JPG dahulu.

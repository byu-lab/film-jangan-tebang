# Jangan Tebang Dulu — film kebun pertama (Motion Grafis Islami)

Tahap: naskah + VO + preview adegan. **Render full/GitHub belum dijalankan** — menunggu persetujuan preview dari Gar.

## Isi
- `naskah.txt` — naskah final terkunci 8 segmen, 110 kata
- `vo.mp3` — VO TTS Indonesia (speed 100), terukur **57,04 detik**
- `film.blend` — scene film 23 MB, tekstur packed (<25 MB), 1080×1920, 24 fps, **1.442 frame** (57,04 dtk VO + 3 dtk penutup logo lentera emas)
- `preview/kontak-film.png` — 1 frame per segmen + penutup (540×960)
- `subtitle/` — 42 overlay PNG (subtitle 1–4 kata, kata kunci kuning, 3 headline) + `manifest.json` timing dari batas hening VO
- `buat_film.py`, `buat_subtitle.py` — script bangun ulang dari `open-world-detail.blend`
- `render_github.py` + `.github/workflows/render.yml` — render chunk GitHub Actions, 24 chunk × 61 frame

## Segmen (batas dari hening VO terukur)
| Seg | Detik | Shot |
|---|---|---|
| 1 | 0,00–4,07 | Makro gergaji + tunggul, headline JANGAN TEBANG DULU |
| 2 | 4,07–9,70 | Wide kebun, jalan mocap |
| 3 | 9,70–16,47 | Medium menatap bunga, gergaji diturunkan |
| 4 | 16,47–24,61 | Makro bunga pepaya jantan, menunjuk |
| 5 | 24,61–32,08 | Close-up paham, headline BUKAN GAGAL |
| 6 | 32,08–39,97 | Medium memetik bunga + keranjang |
| 7 | 39,97–48,58 | Wide sore menyiram, cahaya hangat |
| 8 | 48,58–57,04 | Close-up berdoa, headline QS AL-BAQARAH: 153 |
| Penutup | 57,04–60,04 | Logo lentera emas 2,5D di Dark Slate |

Subtitle/headline adalah plane overlay parent kamera (screen-fixed, tidak mengikuti rotasi kamera, tidak menempel di benda), visibility ter-keyframe per chunk kata.

## Perbaikan detail sebelum film (set detail-realistis)
1. Daun pepaya: displacement lekuk menjari + tepi melengkung turun + solidify — bervolume, tidak pipih seperti payung.
2. Plastik tunggul: transmission 0,72, alpha 0,55, roughness 0,14 — bening terbaca; tali merah dirampingkan.
3. Jalan batu: warna brick/ramp digelapkan ±0,37× total — seimbang siang tropis, tidak terbakar.
4. Makro gergaji: kamera mundur + lens 42 — gergaji utuh dalam frame.
Kontak-detail diperbarui di `~/workspace/open-world/detail-realistis/kontak-detail.png`.

## Estimasi render GitHub (jujur)
- Contoh open world kemarin: 96 frame, 8 chunk, selesai 19 mnt 54 dtk → ±1,66 mnt/frame per runner pada 1080×1920, 16 samples.
- Film ini 1.442 frame, workflow 24 chunk × 61 frame: per chunk ±61 × 1,66 ≈ 101 mnt + install Blender ±5 mnt.
- Bila 24 job jalan paralel penuh: **±1,8 jam** dinding. Bila antrean concurrency akun membatasi, realistis **2–4 jam**.
- Opsi samples 8: kira-kira separuhnya (±1–2 jam), kualitas sedikit di bawah.
- Setelah render: unduh 24 artifact, gabung frame + `vo.mp3` (VO mulai frame 1, penutup 3 dtk tanpa VO), verifikasi ffprobe 1080×1920/24fps/60,04 dtk.

## Kekurangan jujur preview
- Plastik tunggul masih sedikit susu, belum bening penuh.
- Segmen 4 makro bunga: bunga kecil di kiri frame, tiang lentera masih dekat tengah.
- Keranjang/penyiram properti sederhana; air siraman kerucut transparan sederhana.
- Gerakan antar pose segmen interpolasi pose (bukan mocap penuh kecuali segmen 2 jalan); ekspresi wajah terbatas.
- Jenggot kasar dari sangat dekat (warisan mesh).

## Daun pepaya diperbaiki (2026-12-15)
Daun pepaya di scene film diganti daun prosedural menjari 7 lobus terbelah anak
lobus runcing, lekuk dalam, tangkai panjang, mahkota payung muda-tua-kuning
(script `~/workspace/open-world/detail-realistis/daun_pepaya_asli.py`, sama dengan
set detail-realistis). Preview 8 segmen + penutup dirender ulang,
`preview/kontak-film.png` diperbarui. Film.blend 22,4 MB tekstur packed.
Render full/GitHub tetap menunggu persetujuan Gar.

## Tulang daun ditambahkan (2026-12-15)
Tulang daun pepaya kini terbaca di permukaan atas helai (utama menjari +
cabang sekunder menyirip, daun tua lebih kuning) di semua 176 daun scene
film. Preview 8 segmen + penutup dirender ulang, `preview/kontak-film.png`
diperbarui. Film.blend 22,5 MB tekstur packed 54/54, 1.442 frame utuh.
Render full/GitHub tetap menunggu persetujuan Gar.

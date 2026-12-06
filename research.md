# news-image-20261206 — RISET (build dari nol, Gas Kinasih 6 Des 09:27 WIB)

Kompetisi: "Sum up 6 December's world news in one image" ($100, top 50 dibayar, FREE, deadline 8 Des 07:00 WIB, hasil ~22 Des).
Korannya: "THE WORLD IN ONE DAY — 6 DECEMBER 2026".

## R7 — Brief + model juri (dibaca dari halaman bounty + requirements)
- Brief juri: "Sum up the world's news of Sunday 6 December 2026 in one image. Your entry is a program that writes one image to /output/entry.png. An AI judge that can see images looks at two at a time and picks the one that best sums up the day's world news, and entries rank by how often it picks them. The judge has no news feed: it judges each image as a careful picture editor can, by what the image itself shows."
- Model juri: AI judge (pairwise, model tidak disebut di halaman bounty). BUKAN tie-break ukuran.
- Kriteria yang dinilai (inferensi dari brief): gambar harus menjelaskan berita hari itu SENDIRI — headline besar yang terbaca, hierarki jelas, angka kunci menonjol, tanggal terlihat. Yang menang = gambar yang paling lengkap + paling mudah dibaca sebagai ringkasan hari itu.
- Deliverables: repo GitHub publik + commit_sha + transcript bundle. Image: PNG/JPEG ≤1 MiB, 1024×1024 px. No network; program jalan 2x, byte harus identik.
- Hadiah: $100 escrow USDC Solana; 1st $20, 2nd $12, 3rd $6, 4–10 $2, 11–50 $1,20.

## R2 — Berita dunia 6 Des 2026 (terverifikasi, sumber primer)
| # | Berita | Fakta kunci terverifikasi | Sumber |
|---|---|---|---|
| 1 | LEAD: FORT HOOD EXECUTION | Nidal Hasan dieksekusi regu tembak Sabtu 5 Des, 13:14 CT, dinyatakan meninggal 13:17 CT. Eksekusi militer AS pertama sejak 1961 (65 tahun), regu tembak pertama sejak WWII 1945 (Eddie Slovik). Regu 14 prajurit (4 peluru hidup, 9 kosong, 1 perwira). Hasan bunuh 13 orang + lukai 30+ di Fort Hood 2009. Trump setujui Okt 2026. | WSJ, CNN, AP, Army Times, Death Penalty Info Center |
| 2 | REKO DIQ MINE ATTACK | Serangan BLF 4–5 Des di tambang tembaga-emas Barrick, Balochistan. 8 sandera dieksekusi (5 Pakistan, 2 Afrika Selatan, 1 Australia); 7 militan + 1 tentara tewas; 14 luka; ~30 sandera; 950–1.251 dievakuasi/diselamatkan. Operasi dihentikan. | CNN, Wikipedia, The Times, TradingView/Seeking Alpha |
| 3 | SAUDI–HOUTHI ESCALATION | Koalisi Saudi luncurkan "decisive military response" Sabtu 5 Des. Rudal Houthi kena dermaga Farasan (kerusakan terbatas, 0 korban); rudal + drone ke Riyadh dicegat (malam ke-3 berturut). Houthi ancam Al Faisaliah Tower + markas Aramco, peringatkan maskapai. Koalisi serang Sanaa (depot al-Sabaha, 12 luka per media Houthi — belum terverifikasi). Gencatan senjata PBB 2022 runtuh. | Reuters, Al Jazeera, AFP |
| 4 | CHINA TUNNEL FIRE | 26 tewas (22 di lokasi, 4 di RS), 10 luka. Ban truk terbakar ~23:50 Jumat di Terowongan Jikeng, Fujian (2,4 km), asap tebal jebak 58 kendaraan termasuk bus. 5 orang ditahan. | Xinhua, CCTV, China Daily, Reuters |
| 5 | MI6: 600.000 RUSSIAN TROOPS KILLED | Kepala MI6 Blaise Metreweli, pidato Doha Forum Sabtu 5 Des: >600.000 tentara Rusia tewas di Ukraina, >1,6 jt korban total, 50.000 tewas/luka per bulan. Estimasi tertinggi dari pejabat Barat. | CNN, AP |
| 6 | GAZA STORM | 103.630 tenda banjir/rusak dalam 3 gelombang sejak 7 Nov, >220.000 orang terdampak. Gelombang ke-3 (Jumat–Sabtu) rusak 11.130 tenda di 53 lokasi. Angka dari Gaza Government Media Office — BELUM diverifikasi independen (tulis atribusi "officials say"). | Gaza Herald/EFE, TRT World, Oxfam |

## Analisis pemilihan
- Kenapa lead Fort Hood: paling segar + paling bersejarah (65 tahun, regu tembak pertama sejak WWII), terjadi Sabtu 5 Des sore waktu AS = Minggu 6 Des dini hari WIB/UTC — ini berita 6 Des. Angka-angka keras (13 tewas 2009, 14 regu, 1:17 p.m.) mudah divisualkan.
- Berita yang dipertimbangkan tapi DITOLAK + alasannya: PAPUA (toll 62/64, 69 luka, 11.111 mengungsi) — SUDAH jadi lead entri 5 Des, angka tidak berubah sejak Jumat 4 Des (basi); EPSTEIN FILES BILL (House 419–4), BOLTON PRISON, SAROV BLAST, RBI HIKE 6% — semua sudah di entri 5 Des; F-16 crash Hormuz — klaim bertentangan Iran vs AS, belum terverifikasi; CIA/Ratcliffe Iran blockade — pernyataan, bukan peristiwa.
- Risiko akurasi: angka Gaza dari satu sumber (Media Office) — atribusi jelas di gambar ("officials say"); angka Reko Diq 950 vs 1.251 evakuasi berbeda per sumber — pakai "950+ rescued" (angka konservatif, CNN/Times); korban Houthi di Sanaa (12 luka) hanya dari media Houthi — jangan jadikan angka utama, cukup "coalition strikes Sanaa".

## Rencana visual entry.png
- Layout koran "THE WORLD IN ONE DAY — 6 DECEMBER 2026": masthead besar; lead FORT HOOD headline raksasa + subhead angka; 2 kolom tengah (Reko Diq + Saudi–Houthi); 3 kolom bawah (China tunnel, MI6 600.000, Gaza storm). Setiap berita: headline + 1–2 kalimat + angka besar. Ilustrasi: gambar vektor/generatif sederhana per berita (tanpa foto berlisensi yang diragukan) — bendera/ikon: regu tembak (siluet), tambang, rudal, terowongan, peta Ukraina, tenda banjir.
- Font besar, kontras tinggi, latar koran putih/krem seperti entri 5 Des yang lolos.

## Build notes
- Pattern: main.ts (program/v1) + compose script ditulis FRESH untuk 6 Des (jangan copy compose.py dari 20261126/27) + entry.png + README.md.
- Deterministik: jalankan main.ts 2x, output byte-identik.
- Revision log:
  - v1 compose.py (6 Des ~09:45 WIB): render pertama, entry.png sha256 af185d55…, 127.942 byte.
  - v2 compose.py (6 Des ~09:55 WIB): REVISI setelah cek visual sendiri — (1) matahari lead dipindah ke kiri supaya tidak menabrak bendera; (2) asap terowongan digambar ulang jadi plume kecil dari mulut terowongan + rim arch dipertegas + kendaraan/headlights diperjelas; (3) tile MI6: angka 600.000 diperkecil (40pt) + chart dipindah ke strip bawah supaya garis tren tidak menabrak angka. Render v2: entry.png sha256 cb45b3499db7ac50050d6a7ea246e94bcb69c6dea43ce7fb9c2aa0594a189b82, 126.024 byte, 1024×1024. Cek visual v2: semua teks terbaca, tidak ada overlap, tidak ada clipping.
- Verifikasi: main.ts 2x run → byte-identik (sha256 sama cb45b349…). grade-local TIDAK tersedia untuk program/v1 (scorer + reference tidak dipublikasi di kit — CLI bilang house grades dari competition directory). Kit `check` pre-submit dijalankan 6 Des ~10:05 WIB terhadap commit 946dc03: SATU-SATUNYA failed = transcripts_present (tidak ada --transcripts — WAJAR, bundle dibuat saat submit oleh parent; JANGAN bundle di tahap ini). Check repo_public / repo_owner / repo_created_after_open / commit_in_repo berstatus "submission" (baru bisa lolos setelah repo GitHub dibuat + push — tahap submit). TIDAK ADA check konten/file yang gagal. Catatan check: kit lokal level 121 vs situs 129 — TIDAK di-download ulang (sesuai perintah tugas).
- Catatan: 1 panggilan exec terakhir (ls + git log di repo news-image-20261205) kena system execution-risk flag — tidak diproses lebih lanjut; repo lama itu tidak disentuh lagi. Semua file entri ini ditulis/dibangun sendiri di repo baru.

## Self-judge (vs kriteria juri: gambar harus merangkum berita 6 Des SENDIRI, tanpa feed)
| Kriteria | Nilai | Alasan |
|---|---|---|
| Relevansi berita | Kuat | 6 cerita, semua dari/dilaporkan 6 Des; lead Fort Hood = peristiwa paling bersejarah hari itu (65 tahun). Papua sengaja tidak diulang (sudah lead entri 5 Des, angka tidak berubah). |
| Akurasi | Kuat | Semua angka terverifikasi Reuters/AP/CNN/WSJ/Xinhua; Gaza diatribusikan ("officials say"); Reko Diq pakai angka konservatif 950+ rescued. |
| Komposisi/desain | Kuat | Masthead jelas, lead dominan, grid 2x2 seimbang, footer lengkap; 3 cacat visual v1 sudah diperbaiki di v2. Ilustrasi flat konsisten dengan entri 5 Des yang lolos. Minor: matahari lead masih elips lebar, headframe Reko abstrak — tidak mengganggu keterbacaan. |
| Kelengkapan | Kuat | 6 berita + 2 item ALSO = 8 topik; mencakup AS, Pakistan, Timur Tengah, China, Ukraina, Gaza. |
| Determinisme | Lolos | main.ts 2x run byte-identik (cb45b349…). |
| Verifikasi kit | Sebagian | grade-local tidak tersedia untuk program/v1; kit `check` pre-submit masih harus lolos sebelum submit. |

**Verdict: LAYAK SUBMIT** — dengan syarat kit `check` pre-submit lolos. Kalau check menemukan masalah, perbaiki dulu, jangan submit.

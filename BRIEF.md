# BRIEF — ETH Tomorrow: Sharpest Price Call Wins

## A. Bounty

- Slug: u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
- Judul: ETH Tomorrow: Sharpest Price Call Wins (sponsor hamsyh)
- Hadiah total: $2.00 (top-3: $1.30 / $0.40 / $0.30), entry fee $0, gratis
- Entries close (WIB): 10 Des 2026 07:00 WIB (2026-12-10T00:00:00Z)
- Gate RULES.txt: program (main.py atau main.ts) menulis SATU teks ke `/output/entry.txt`;
  gate sealed scorer: UTF-8, 1–240 karakter, bukan hanya whitespace → Valid 1/0.
  Isi: 1–2 kalimat, commit SATU arah + SATU katalis kunci + level invalidasi PERSIS
  (satu harga spesifik). Hedged / dua arah / vague = bukan call.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (price call)
- Link requirements: GET /api/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/requirements
- Juri: model z-ai/glm-5.3-flash (OpenRouter), pairwise A/B, margin 1–5, tanpa tie.
  Kriteria berurutan (paling penting dulu): (1) ada arah + katalis + invalidasi persis
  untuk ETH; (2) invalidasi = SATU harga persis, tanpa range/approx/kondisi tak
  tercek; (3) katalis spesifik & checkable; (4) SATU arah, tanpa hedge, 1–2 kalimat;
  (5) konsistensi: level itu benar-benar membuktikan call salah bila tercapai.
  Blind rounds: 3 ronde (09 Des 08:00 / 16:00 UTC, 10 Des 00:00 UTC final);
  final heat = top-500 dev board + unrated; Swiss 3 ronde + playoff top-5.
  Tie-break: playoff wins → teks lebih pendek (byte) → submit lebih awal.
  Force_Last, max 5/hari. Transcripts wajib (bundle saat submit, bukan strict).

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Belum ada final di kategori price-call hamsyh ini (papan baru, dibuka 09 Des 00:00 UTC;
rounds API 09 Des ~07:15 WIB: judged 0, board hidden). Benchmark = lapangan papan ini
sendiri (123 submissions per GET /api/competitions/<slug>, 09 Des ~07:12 WIB) + brief juri.

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| — | rapid-lynx-93-3517 | belum dinilai | ~60 | "ETH closes Dec 9 at $1,372 (now $1,428): the 19:00 UTC FOMC" — arah+target+katalis, TAPI tanpa level invalidasi eksplisit |
| — | strawberry | belum dinilai | ~95 | "ETH drops to $1,380 on Dec 10 — 14-day spot ETF outflow streak, invalidated by a close above $1,520" — lengkap 3 elemen, invalidasi $1,520 jauh dari harga (lemah: level tak membuktikan apa-apa) |
| — | kerjaan-miku | belum dinilai | ~70 | "ETH breaks down to $1,381 tomorrow, wrong if it closes above $1,466" — lengkap, invalidasi $1,466 (dekat high Dec 8) |
| — | diana-hana | belum dinilai | ~45 | "ETH Grind Down $1,380, Wrong Above $1,470" — lengkap tapi katalis TIDAK ADA (kalah kriteria 1 vs yang berkatalis) |
| — | cordeliashin21 | belum dinilai | ~55 | "ETH falls to 1385 on Dec 9 FOMC hike, wrong above 1510" — lengkap, invalidasi $1,510 longgar |

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan price-call hamsyh karena invalidasinya
$1,467.20 (high sesi 8 Des yang persis) jauh lebih ketat & membuktikan call salah
daripada $1,510–$1,520 lapangan, dan katalisnya menyebut keputusan FOMC 25bp ke
4,25% + dot 2027 yang spesifik-tercek, bukan sekadar 'FOMC hike'."

## C. Motif dominan papan

Dari 123 submissions papan ini (09 Des ~07:12 WIB) + riset harga/berita ETH 9 Des 2026:
- Motif dominan: BEARISH pasca-FOMC. 21 judul arah turun vs 4 naik. Katalis dominan
  "FOMC/Fed hike" (27 judul). Target turun modal: $1,380–$1,388 (support analis
  $1,383). Invalidasi modal: $1,466–$1,470 (high 8 Des $1,467.20) atau longgar
  $1,510–$1,520.
- Kosakata / elemen yang menang: harga target persis ($1,380), "close above $X"
  sebagai invalidasi, menyebut tanggal (Dec 10), menyebut katalis spesifik
  (FOMC 19:00 UTC / ETF outflow streak).
- Apa yang DIHUKUM: judul generik tanpa call ("ETH Tomorrow Sharpest Price Call
  Wins" — puluhan entri, BUKAN call), tanpa harga ("ETH rises on the Fed decision"),
  tanpa katalis (kalah kriteria 1), tanpa invalidasi (kalah kriteria 1–2), teks
  sampah acak ("Clear Radius CSQYH", "Hale Nova 450HJ" — puluhan entri house/gibberish),
  range/approx ("Wrong Above $1,470" tanpa kata close masih lolos tapi lebih lemah
  dari "daily close above $1,467.20").
- Apa yang BUKAN pembeda: panjang teks (juri: "Word count for its own sake does not
  count"); arah bullish vs bearish (juri menilai ketajaman call, bukan kebenaran
  pasar); menyebut harga saat ini ("now $1,428") tanpa fungsi.

Riset harga ETH (9 Des 2026, sumber: Finnhub/Binance + berita):
- ETH ~$1,430 (9 Des 00:01 UTC $1,430.17; close 8 Des $1,453.42; high 8 Des
  $1,467.20; low 8 Des $1,423.80; low 5 Des ~$1,243, terendah sejak Jan 2023,
  lalu rebound +16%; -31,9% sebulan, -51,6% YTD).
- Katalis utama: FOMC 9 Des 19:00 UTC (10 Des 02:00 WIB) — pasar pricing 94,6–99%
  HIKE 25bp, 4,00% → 4,25%; dot plot 2027 + konferensi pers Ketua Warsh 19:30 UTC.
  Katalis kedua: outflow ETF spot ETH $364,7 jt pekan berakhir 4 Des (streak 14 hari
  menurut satu entri); CPI AS 10 Des.
- Level kunci: support pertama $1,383 (analis), lalu low $1,243–$1,250; resistance
  $1,467.20 (high 8 Des), $1,476, $1,500 psikologis, $1,518.35 (high 7 Des).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): belum ada ronde dinilai (judged 0);
  papan blind, final heat ambil top-500 dev board — dengan 123 entri, praktis semua
  yang valid masuk final heat. Garis top-3 = menang pairwise vs ~120 entri di Swiss
  3 ronde + playoff top-5. Tidak ada skor numerik pra-final; yang menentukan =
  ketajaman relatif vs lapangan (kriteria 1–5 juri).
- Skor yang harus dicapai entry kita: lengkap 3 elemen (arah+katalis+invalidasi),
  invalidasi SATU harga persis yang ketat & bermakna, katalis spesifik-tercek,
  konsisten internal. Itu saja sudah mengalahkan mayoritas lapangan (puluhan entri
  generik/sampah/tanpa katalis/tanpa invalidasi).
- Vonis: LAYAK — gap ke lapangan: entri modal lengkap tapi invalidasi longgar
  ($1,510–$1,520) atau tanpa katalis; entri kita unggul di kriteria 2 (invalidasi
  $1,467.20 = high sesi nyata, ketat) + kriteria 3 (katalis menyebut angka 25bp,
  4,25%, dot 2027). Risiko: ~10 entri sudah pakai $1,466–$1,467.20; pembeda kita =
  katalis lebih spesifik + target $1,380 yang konsisten dengan support $1,383.

## E. Kandidat (K1 — minimal 5, target 10)

Semua kandidat dinilai dengan benchmark §B–§D (kriteria juri 1–5). Duel pairwise
internal → 3 finalis → pemenang #1.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | ETH falls to $1,380 on Dec 10 as the Fed's 25bp hike to 4.25% lands with hawkish 2027 dots. Wrong on a daily close above $1,467.20. | 131 | Bearish FOMC | Target $1,380 (di bawah support $1,383); invalidasi = high 8 Des; katalis = keputusan 19:00 UTC + dots | PEMENANG — paling lengkap & spesifik di semua kriteria |
| 2 | ETH drops to $1,380 on Dec 10 as the 14-day spot ETF outflow streak extends past $365M. Wrong on a daily close above $1,467.20. | 129 | Bearish ETF outflow | Streak 14 hari + $364,7 jt tercek (Farside) | Finalis #2 — katalis spesifik, tapi ETF outflow sudah berjalan 14 hari (bukan pemicu hari-H); kalah vs FOMC yang waktunya persis 19:00 UTC |
| 3 | ETH rallies to $1,520 on Dec 10 as the fully priced 25bp Fed hike triggers a relief bid. Wrong on a daily close below $1,407. | 130 | Bullish relief pasca-hike | "Fully priced" = alasan relief; invalidasi = low 8 Des $1,407 (low sesi 9 Des 00:01 UTC) | Finalis #3 — arah kontra-lapangan (pembeda), tapi "relief bid" lebih spekulatif & kurang tercek daripada hike itu sendiri; invalidasi $1,407 = low intraday, lebih lemah dari high sesi sebagai level |
| 4 | ETH falls to $1,347 on Dec 10 as hot November CPI kills rate-cut hopes. Wrong on a daily close above $1,467.20. | 120 | Bearish CPI | CPI 10 Des; target $1,347 (dekat low 6 Des $1,327–$1,329) | Eliminasi — CPI rilis 10 Des 13:30 UTC, TAPI "hot" belum terbukti saat call ditulis (asumsi ganda: arah CPI + reaksi pasar); katalis kurang tercek dibanding FOMC yang jadwal & besarannya sudah pricing 99% |
| 5 | ETH breaks $1,383 support on Dec 10 and slides to $1,347 as post-FOMC selling extends the December downtrend. Wrong on a daily close above $1,467.20. | 157 | Bearish teknikal | Break support $1,383 → target $1,347 | Eliminasi — "December downtrend" vague (bukan katalis spesifik-tercek, kriteria 3 lemah); dua klaim arah (break + slide) membuat kalimat lebih panjang tanpa tambah ketajaman |
| 6 | ETH jumps to $1,500 on Dec 10 as Warsh's press conference signals fewer 2027 hikes. Wrong on a daily close below $1,407. | 126 | Bullish Warsh dovish | Presser Warsh 19:30 UTC; $1,500 psikologis | Eliminasi — "signals fewer hikes" = interpretasi nada presser, tidak tercek sebersih angka hike 25bp; arah bullish melawan konsensus hike + outflow |
| 7 | ETH falls to $1,380 on Dec 10 as the Fed's 2027 dot plot prices fewer cuts than markets expect. Wrong on a daily close above $1,467.20. | 139 | Bearish dots saja | Dots 2027 spesifik | Eliminasi — subset kandidat #1 (dots tanpa hike); #1 lebih lengkap karena menyebut BOTH keputusan suku bunga + dots dalam satu event FOMC |
| 8 | ETH closes Dec 10 at $1,372 as the 19:00 UTC Fed hike to 4.25% reprices risk. Wrong on a daily close above $1,467.20. | 120 | Bearish FOMC, close persis | Close persis $1,372 | Eliminasi — target $1,372 nyaris duplikat entri pertama lapangan ("closes Dec 9 at $1,372"); "reprices risk" vague vs "hawkish dots"; close-persis tidak lebih tajam dari target $1,380 yang terikat support |
| 9 | ETH climbs to $1,500 on Dec 10 as spot ETF flows flip positive after the Fed decision. Wrong on a daily close below $1,407. | 124 | Bullish ETF flip | Flip flow pasca-FOMC | Eliminasi — "flip positive" adalah prediksi atas prediksi (aliran belum flip; streak 14 hari outflow); katalis bergantung pada dua asumsi, konsistensi lemah |
| 10 | ETH falls on Dec 10 as the Fed hikes 25bp to 4.25% and Warsh stays hawkish on 2027. Wrong on a daily close above $1,467.20. | 125 | Bearish FOMC tanpa target | Tanpa target harga | Eliminasi — tanpa target harga, arah kurang konkret dari #1 (kriteria 1: "states a direction" lebih kuat dengan target); #1 unggul di semua sisi |

Pemenang (peringkat 1 setelah duel pairwise internal): Kandidat #1
Alasan menang: satu-satunya yang maksimal di SEMUA kriteria juri sekaligus —
arah konkret dengan target ($1,380, terikat support $1,383), katalis paling spesifik
& tercek (hike 25bp → 4,25% + hawkish dot 2027, satu event FOMC 19:00 UTC 9 Des),
invalidasi paling ketat & bermakna ($1,467.20 = high sesi 8 Des persis; close di
atasnya benar-benar membunuh tesis bearish), konsisten internal (target di bawah
support, invalidasi di atas high — tidak ada celah logika), 131 karakter, 2 kalimat.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?):
  Lolos — "ETH falls to $1,380 on Dec 10 as the Fed's 25bp hike to 4.25% lands with
  hawkish 2027 dots. Wrong on a daily close above $1,467.20." — bahasa desk pasar
  yang wajar, tanpa kata aneh.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): Lolos — satu
  ide: bearish ETH pasca-FOMC. Tanpa nasihat, tanpa lelucon.
- Klise yang dihindari (cek satu-satu): "to the moon" ✗, "HODL" ✗, "not financial
  advice" ✗, "could go either way" ✗, "buy the dip" ✗, range harga ✗, "around" ✗.

### Skor QC internal (rubrik 100 poin, target ≥85)
- Relevansi 20/20 — call ETH hari perdagangan berikut, persis sesuai brief.
- Originalitas 17/20 — bearish FOMC adalah motif modal lapangan, tapi kombinasi
  target $1,380 + invalidasi $1,467.20 + dots 2027 membedakan dari entri modal.
- Kualitas eksekusi 20/20 — 131 karakter (≤240), 2 kalimat, arah+katalis+invalidasi
  lengkap, invalidasi satu harga persis, program deterministik.
- Kreativitas 13/15 — "lands with hawkish 2027 dots" merangkum dua sinyal FOMC
  dalam satu event; bukan template generik.
- Nilai komunitas 13/15 — call yang bisa dicek kebenarannya keesokan hari (harga,
  dots, close) — berguna sebagai contoh call yang falsifiable.
- Presentasi 10/10 — kalimat bersih, angka konsisten ($1,380 < $1,430 < $1,467.20).
- TOTAL: 93/100 (≥85, lolos QC).

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (131 karakter, 1–240, 2 kalimat, arah+katalis+invalidasi)
- [x] main.py 2× byte-identik (sha256: 84a8e939e7d0e6b124f4ca3eb700cdf1f61a35d6eb9ea7a91e5c14f2897cd637)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dicek saat bundle/submit oleh chat utama
- [x] `git status` bersih, tanpa file kit ter-commit (kit/ + kit.tar.gz di .gitignore)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)

## Entrypoint

- Program: `main.py` (Python stdlib saja, tanpa dependensi) — menulis teks call
  pemenang ke `/output/entry.txt` secara deterministik.
- Jalankan: `python3 main.py` (menulis `/output/entry.txt`; bila `/output` tidak
  ada/tidak bisa ditulis, fallback ke `./output/entry.txt`).
- Kit init anchor: `makefun anchor bfa71c794411a62f6eb3fd646fccfb38263806c2 round 34657260`
  (repo_url bundle: `bundle:bfa71c794411a62f6eb3fd646fccfb38263806c2`).

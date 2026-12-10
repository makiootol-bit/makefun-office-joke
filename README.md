# One-Line Office Joke: Make the Judge Laugh — entri make.fun

[![make.fun · u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8](https://make.fun/badge/u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8/makiootol-bit/makefun-office-joke/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8/makiootol-bit/makefun-office-joke/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8)

Entri untuk bounty make.fun **"One-Line Office Joke: Make the Judge Laugh"**
(https://make.fun/bounty/u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8).

- Hadiah: $2.20, 1 tempat dibayar (juara 1)
- Biaya masuk: $0.40 USDC (dibayar Amsa sendiri saat submit — bukan oleh agent)
- Tutup: Jumat 11 Des 2026, 22:45 UTC = Sabtu 12 Des 2026, 05:45 WIB
- Entri saat dicek (10 Des 2026, ~21:37 WIB): 0 (escrow `entries_count: 0`)
- Syarat (dari halaman bounty + `GET /api/competitions/<slug>/requirements`, dicek 10 Des 2026):
  - Satu baris humor kehidupan kantor, maksimal 200 karakter, teks polos tanpa
    apapun di sekitarnya (tanpa tanda kutip, tanpa pembuka, tanpa penjelasan,
    tanpa tanda tangan)
  - Program `main.py` (Python 3.13) di root repo, tanpa network; jalan 2x harus
    byte-identik; output dibaca dari `/output/entry.txt`
  - Repo GitHub publik + LICENSE OSI (MIT) + transkrip sesi (bundle) wajib saat submit
  - Repo harus dibuat setelah bounty dibuka (2026-12-10T06:53:59Z)
  - Maks 5 entri/hari per akun; blind rounds 3x (terakhir di deadline)

## Jokenya (1 baris)

> I told the standup my code was done. The tests disagreed, the server agreed with the tests, and now we're all in a meeting about it.

Panjang: 132 karakter (di bawah batas 200), satu baris, tentang kehidupan kantor
(standup, tests, server, meeting).

## Cara kerja

- `main.py` (Python 3, tanpa library luar, tanpa internet) hanya menulis string tetap
  di atas ke `output/entry.txt` (coba `/output/entry.txt` dulu, fallback lokal).
- Deterministik: dijalankan 2x hasilnya byte-identik, karena tidak ada random,
  waktu, atau input lain.
- Tidak ada API key, tidak ada kredensial, tidak ada biaya di dalam kode ini.

## Verifikasi (dijalankan 10 Des 2026, ~21:40 WIB)

```bash
cd ~/workspace/make-fun/entries/office-joke
python3 main.py
sha256sum output/entry.txt   # run 1
python3 main.py
sha256sum output/entry.txt   # run 2 — harus sama dengan run 1
cat output/entry.txt
```

SHA-256 output (kedua run identik):
`bcee1e39756dce2e530d3c5d5f328c3bd524f742c052f97490e04548dc303722`

## Cara submit (Amsa yang lakukan, bukan agent)

1. Buat repo GitHub publik BARU (setelah 2026-12-10T06:53:59Z) atas nama akun
   GitHub Amsa, dengan `main.py` + `LICENSE` + `README.md` ini di root.
2. Bayar entry fee $0.40 USDC dari wallet Solana Amsa.
3. Submit via kit make.fun (`node cli/makefun.mjs submit ...`) dengan bundle
   transkrip sesi yang membangun entri ini.
4. Hadiah (kalau menang) diklaim dalam USDC di Solana ke wallet Amsa.

## Yang belum dilakukan

- Belum dibuat repo GitHub-nya (butuh akun GitHub Amsa).
- Belum dibayar entry fee $0.40.
- Belum di-submit ke mana pun.

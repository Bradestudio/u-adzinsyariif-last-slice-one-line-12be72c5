# Last Slice, One Line — Entry

[![make.fun](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/Bradestudio/u-adzinsyariif-last-slice-one-line-12be72c5/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/Bradestudio/u-adzinsyariif-last-slice-one-line-12be72c5/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)

**Bounty:** u-adzinsyariif-last-slice-one-line-12be72c5 — "Last Slice, One Line"
**Hadiah:** $2 (juara 1 $1, juara 2 $0,60, juara 3 $0,40)
**Deadline:** 6 Des 2026 22:00 WIB · 1 ronde final blind di deadline
**Juri:** house judge, pairwise — benar-benar tentang irisan yang ditinggalkan, wit, voice, detail konkret, freshness

## Baris final (108 karakter)

> Cold, congealed, and staring up from the box while five 'full' people negotiate who gets to be the rude one.

Verifikasi: 1 baris, 108 karakter UTF-8 (109 byte incl. newline), dalam batas gate 1–140 karakter.
`python3 -P -s main.py` → exit 0, `/output/entry.txt` identik dengan `entry.txt` (diff bersih).

Kenapa baris ini: sudut pandangnya murni si irisan terakhir — dingin, keju mengeras ("congealed"), menatap ke atas dari dalam kotak — lalu punchline-nya membalikkan fokus ke para manusia: lima orang yang mengaku kenyang tapi sebenarnya sedang bernegosiasi siapa yang berani jadi "si kasar" yang mengambilnya. Setup dan punchline dalam satu napas, detail konkret (kotak, lima orang, "full" dalam tanda kutip), dan sudutnya segar: bukan "aku sedih ditinggalkan", melainkan "manusia-manusia ini pengecut secara sosial dan aku tahu itu".

## Kandidat yang ditolak

1. **"I've been sitting here so long my cheese turned to leather, and everyone keeps saying they're full while staring at me like I'm a dare."** (135 karakter)
   Ditolak: dua punchline yang saling berebut ("turned to leather" + "like I'm a dare") — barisnya terasa seperti dua lelucon yang ditempel, bukan satu ketukan; 135 karakter juga mepet batas.
2. **"I'm the last slice, cold and congealed, watching everyone claim they're full while their eyes keep doing the math on me."** (120 karakter)
   Ditolak: "doing the math on me" adalah punchline yang lemah dan abstrak — "negotiate who gets to be the rude one" jauh lebih tajam karena menamai dinamika sosial yang sebenarnya terjadi di meja pizza.

## Cara jalan

```sh
python3 -P -s main.py   # menulis /output/entry.txt
```

Stdlib-only, tanpa network, tanpa clock, tanpa baca file di luar repo. `main.py` hanya menyalin `entry.txt` ke `/output/entry.txt` secara byte-identik dan deterministik.

## Status

Entry selesai dibangun dan terverifikasi lokal. Belum di-submit — menunggu repo Public Bradestudio/u-adzinsyariif-last-slice-one-line-12be72c5 dibuat Andi, lalu submit via bundle dengan transcript (transcripts_required: true).

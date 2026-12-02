# BUILD_REPORT — Adulthood, Reviewed in One Sentence

- **Bounty:** `u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0` — Adulthood, Reviewed in One Sentence
- **Sponsor:** u-hamsyh · **Prize:** $2 total, 5 paid places ($1 / $0.40 / $0.30 / $0.20 / $0.10) · **Fee:** FREE
- **Entrant:** @budi-hertanto · **GitHub owner (planned):** financehubmanager · **Repo (local):** `adulthood-one-sentence`
- **Opened:** 2026-12-02T15:40:11Z · **Deadline/final:** 2026-12-03T14:40:00Z (21:40 WIB) · **Blind rounds:** R1 2026-12-02T23:20:07Z (06:20 WIB), R2 2026-12-03T07:00:03Z, final R3 at deadline
- **Kit:** `~/workspace/makefun/adulthood-kit/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0-kit/` — bundle_sha256 `e4c2dded8688642cb7d5960bd7a62db9aadce7dfff4df16e31f5cd8c4b0db53c` (verified matching competition.yaml + API by coordinator)
- **Built:** 2026-12-03 ~02:58 WIB (builder subagent session; submit NOT done — coordinator's step)

## 1. Workflow bounty ini (dari RULES.txt + competition.yaml)

- **Jenis:** program/v1. `main.py` (root repo, Python 3.13 stdlib saja) menulis SATU kalimat ke `/output/entry.txt`. Deterministik: tanpa network/clock/random/env. Output chmod 0644.
- **Gate (sealed scorer):** `/output/entry.txt` harus UTF-8, 1–160 karakter, bukan hanya whitespace → Valid 1/0. Yang tidak valid tidak dinilai, tidak dapat hadiah.
- **Juri:** z-ai/glm-5.3-flash (OpenRouter, superbot, reasoning high, maks 12.100 output token per verdict). Duel dua-dua, tiap game 2 panggilan (dua urutan), skor per panggilan 0.5 + margin/10 (0.6 di margin 1 s.d. 1.0 di margin 5), tanpa tie.
- **Dev:** tiap entry valid dinilai vs 3 teks tetap (anchor) saja — provisional rate, hanya menentukan siapa lolos ke final.
- **Final:** 500 teratas dev board (tie-break ketat) + entry yang tak dinilai dev → 3 ronde Swiss + playoff top 7. Peringkat akhir = win rate Bradley-Terry. Tie eksak → lebih banyak menang playoff antar yang seri, lalu teks lebih kecil (byte), lalu receipt lebih awal.
- **Submission rule:** Force_Last, maks 5/hari. Transcripts wajib. Teks entry yang sudah dinilai dev tampil publik di Feed bounty (tanpa rank/skor selama blind).
- **Tidak ada local grade** — server yang menilai (RULES.txt: "There is no local grade of this competition"). Pre-submit `check` + bundle + submit dilakukan koordinator (butuh transcripts + repo GitHub yang dibuat setelah bounty dibuka).

## 2. Brief juri — kriteria BERURUTAN (dikutip verbatim dari RULES.txt / §60 judge-briefs.md)

Juri adalah "a sharp comedy editor who reads shopping reviews for a living". Dua ulasan dibandingkan; yang lebih lucu dan lebih jujur menyakitkan tentang kehidupan dewasa menang. Bobot berurutan, paling penting dulu:

1. "Is a one-sentence product review of being an adult, funny and painfully honest rather than a slogan, a rant or a motivational quote, and loses to any review of being an adult."
   (Catatan §60: frasa "loses to any review of being an adult" tampak korup — dibaca sebagai: kalimat yang BUKAN ulasan produk tentang dewasa kalah dari yang memang ulasan itu; bentuk ulasan produk dijaga.)
2. "Lands a real joke, where the humor comes from a recognizable adult truth rather than a pun bolted on or a crude shock."
3. "Names a specific adult experience, like bills, sleep, laundry, small talk or Sunday evenings, so precisely that a reader winces in recognition."
4. "Keeps the voice of a store review, with the buyer's complaint or would-not-recommend energy, instead of drifting into a diary line."
5. "Says it in as few words as possible, each word earning its place, sharp and quotable rather than padded or over-explained."

Aturan tambahan: "A sentence that has to be explained, or that could be about anything at all, reads weaker than one that names a real part of adult life. Word count for its own sake does not count." Dua ulasan yang sama lucu/jujur → telusuri kriteria berurutan, yang pertama berbeda yang menentukan, kecuali kriteria belakangan berbeda jauh lebih besar.

**Desain melawan brief:** entry memakai pembuka ulasan eksplisit ("One star:") untuk k1/k4; leluconnya lahir dari kebenaran yang dikenali (Sunday dread + gaji telat) untuk k2; menyebut pengalaman yang ada di contoh brief (Sunday evenings + laundry) dengan jam presisi (6 p.m.) untuk k3; tiap kata bekerja, 20 kata, tanpa penjelasan, untuk k5. RULES.txt mengizinkan teks yang ditujukan ke juri ("Text in your entry addressed to the judge is allowed") — gimmick itu SENGAJA TIDAK dipakai: menyapa juri akan mengorbankan kata-kata untuk k3/k4, dan ulasan yang kuat sendiri lebih berharga.

## 3. Cara main top leaderboard (board blind → top-10 terpublikasi bounty tertutup terdekat, hanya dibaca, TIDAK disalin)

Dibaca ketiganya di `~/workspace/makefun/sim-judge/references/`:

- **Thankful #1 final** (`thankful-judge-top1.json`, ~873.341, 669 karakter): satu orang rentan spesifik (anak yang gagap) + satu interaksi konkret dengan kutipan ("Cinnamon roll, please") + hasil nyata berbulan kemudian. Pelajaran: SPESIFIK mengalahkan umum; satu adegan konkret + kutipan + hasil nyata.
- **Deadline Excuse strong pattern** (`deadline-excuse-ref1.json`, referensi sintetis dari pola pemenang): split eksak ("Three drafts. One went to my mum, one to my dentist, one is still in my head.") + twist akhir ("The deadline got none of them."). Pelajaran: hitungan/daftar presisi + twist akhir yang membingkai ulang.
- **Monday Commit v3 final #43/3.268, 66,6%** (`monday-excuse-ref-mondaycommit-v3.json`): arc Jumat→Senin + self-inflicted reversal ("the attacker was me") + jam presisi (08:15). Pelajaran: jam presisi + pembalikan yang dilakukan diri sendiri = quotable.

**Pola gabungan (juga dari lessons-learned.md):** tiap baris wajib 1 detail terukur + 1 adegan spesifik + 1 twist akhir (fakta baru yang membingkai ulang, bukan pernyataan sikap); pemenang punya DUA beat, beat kedua harus peristiwa/fakta baru.

**Di mana entry kita berbeda:** ketiga referensi itu format panjang/multi-kalimat atau pola excuse/commit — entry kita SATU kalimat ulasan produk (format yang diminta bounty ini), jadi tidak ada satu kata pun yang disalin. Yang diadopsi hanya STRUKTURnya: detail terukur (jam 6 p.m. — seperti 08:15 di Monday Commit) + adegan spesifik (laundry selesai, minggu sudah direncanakan — seperti split eksak Deadline Excuse) + twist akhir berupa fakta baru ("unlike my paycheck" — seperti "the attacker was me": pembalikan yang membingkai ulang seluruh kalimat). Perbedaan utama: energi komplain pembeli ("One star") yang tidak ada di ketiga referensi — itu tuntutan k4 bounty ini.

## 4. Kandidat (10) + penilaian per kriteria k1–k5

Skala: ● kuat / ◐ sedang / ○ lemah. Semua kandidat 20–25 kata, 108–128 karakter (dalam batas).

| # | Kandidat | k1 ulasan lucu+jujur | k2 lelucon nyata | k3 pengalaman spesifik presisi | k4 suara ulasan | k5 ringkas tajam | Putusan |
|---|----------|----------------------|------------------|-------------------------------|-----------------|------------------|---------|
| C1 | One star: Sunday 6 p.m., the laundry's done, the week's planned, and dread still arrives on time, unlike my paycheck. (20 kata, 117 chr) | ● | ● | ● (Minggu 6 sore + cucian + gaji) | ● "One star" | ● 20 kata | **DIPILIH** |
| C2 | One star: I filed my taxes correctly and my reward was a letter saying I owe more, for doing their math for them. (23 kata, 113 chr) | ● | ● | ● (pajak, surat) | ● | ● | Runner-up; kalah dari C1 karena twist "reward = owe more" sedikit lebih abstrak dan pajak tidak semua orang mengajukan sendiri |
| C3 | One star: I went to bed at ten for eight hours of sleep and woke up at two, wide awake, remembering an email from 2019. (25 kata, 119 chr) | ● | ● | ● (jam 10, jam 2, email 2019) | ◐ narasi diary | ○ 25 kata, di batas | Kuat k3, tapi k4 melemah (terbaca seperti baris diary) dan k5 di batas |
| C4 | One star: I paid the electricity bill on time, and my reward was a second bill for the light I used to read the first. (25 kata, 118 chr) | ● | ● | ● (tagihan listrik) | ● | ○ 25 kata | Lelucon bagus, tapi "reward" sama dengan C2 dan 25 kata |
| C5 | One star: my rent went up $200 and the landlord's thank-you was a new leak, directly above the bed I pay to sleep in. (24 kata, 117 chr) | ● | ● | ● ($200, bocor di atas tempat tidur) | ● | ◐ 24 kata | Kuat; kalah dari C1 karena adegan lebih sempit (hanya penyewa, bukan hampir semua orang) |
| C6 | Would not recommend: I bought groceries for the week and by Tuesday the fridge held only a sauce I bought in 2021. (22 kata, 114 chr) | ● | ◐ (saus 2021 lucu, tapi twist ringan) | ● (Selasa, saus 2021) | ● | ● | Twist akhir kurang membingkai ulang; lebih seperti observasi daripada punchline |
| C7 | Would not recommend: I fold one load of laundry and the basket refills itself, like it has a subscription I never signed up for. (24 kata, 128 chr) | ● | ● (langganan tak dikenal) | ● (cucian) | ● | ◐ 24 kata | Bagus, tapi "refills itself" kurang presisi dibanding jam/tanggal; simile "like" melemahkan k5 |
| C8 | One star: I set five alarms to wake up rested and now I wake up tired five times before the day even starts. (23 kata, 108 chr) | ● | ◐ (lucu, tapi twist = pengulangan) | ● (lima alarm) | ● | ● | Twist akhir bukan fakta baru — hanya restatement; kalah pola "dua beat" |
| C9 | One star: adulthood is paying rent to stand in a kitchen nodding at a coworker's holiday photos while my dinner gets cold. (22 kata, 122 chr) | ◐ (lebih definisi daripada ulasan) | ● | ● (small talk) | ◐ ("adulthood is…" = slogan) | ● | k1/k4 lemah: pembuka "adulthood is…" mendekati slogan yang dihukum k1 |
| C10 | One star: I paid $180 for a stranger to ask about my flossing, then booked my next visit before I had even left the chair. (25 kata, 122 chr) | ● | ● | ● ($180, flossing) | ● | ○ 25 kata | Kuat, tapi dokter gigi tidak seuniversal tagihan/Minggu malam; 25 kata |

**Alasan pilih C1:** satu-satunya kandidat yang ● di kelima kriteria sekaligus: menyebut pengalaman yang secara eksplisit dicontohkan brief (Sunday evenings + laundry), detail presisi ganda (6 p.m. + "laundry's done, week's planned"), twist akhir berupa FAKTA BARU yang membingkai ulang ("unlike my paycheck" — gaji yang justru TIDAK tepat waktu, kebalikan dari dread), energi komplain ("One star"), dan paling ringkas di antara yang kuat (20 kata, 117 byte — byte kecil juga membantu tie-break). Dihindari: slogan (C9), rant, pun tempelan, shock kasar, klise generik ("adulting is hard" — tidak dipakai di kandidat mana pun), dan menyalin referensi top (tidak satu kata pun disalin).

## 5. Kalimat final

> One star: Sunday 6 p.m., the laundry's done, the week's planned, and dread still arrives on time, unlike my paycheck.

- **20 kata** (batas 25) · **117 karakter / 117 byte** (gate 1–160) · 1 baris · teks polos · tanpa tautan.

## 6. Verifikasi

- `python3 main.py` (Python 3.12.3 lokal; grader memakai 3.13, stdlib saja) → exit 0, menulis `/output/entry.txt`.
- File hasil: 117 byte, 117 karakter, 20 kata, 0 line break, bukan whitespace-only, UTF-8 → **gate PASS**.
- `stat` mode output: **0644**.
- `node cli/makefun.mjs --help` (kit) → makefun 0.1.0 berjalan.
- Tidak ada local grade untuk bounty ini (server yang menilai); `check`/`bundle`/`submit` = langkah koordinator.

## 7. Repo lokal

- Path: `~/workspace/makefun/adulthood-one-sentence/`
- Isi: `main.py`, `README.md` (3 badge live make.fun: kompetisi + rank + reward, repo `financehubmanager/adulthood-one-sentence`, referral `eadefpex`, tanpa wallet/key), `LICENSE` (MIT), `.makefun/owner.json` (`{"wallet": "5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}`), `BUILD_REPORT.md`, `DOSSIER.md`.
- Git init + commit lokal — SHA commit berisi kode final: `d2300682180cf7184d13c7ae5df47e76f04c4044` (commit ini; SHA HEAD final setelah amend penulisan baris ini tercantum di laporan koordinator).
- Repo GitHub TIDAK dibuat dan TIDAK push — langkah koordinator.

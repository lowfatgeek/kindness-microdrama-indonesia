# Kindness Microdrama Indonesia

**Versi 0.9.0** · Agent Skill · Bahasa Indonesia

> A little kindness can change a life — satu kebaikan kecil bisa mengubah kehidupan seseorang.

Skill untuk membantu AI agent merancang dan memproduksi microdrama fiksi pendek yang orisinal, emosional, dan dekat dengan kehidupan masyarakat Indonesia. Ditujukan untuk YouTube Shorts, Facebook Reels, dan Instagram Reels, mulai dari ide sampai paket produksi video.

Bukan generator cerita sekali pakai: skill menyediakan library pola cerita, karakter, konflik, kebaikan, dialog, sinematografi, evaluasi kualitas, workflow bertahap dengan persetujuan pengguna, dan registry cerita yang sudah disetujui agar produksi berikutnya tidak mengulang konsep yang sama.

## Daftar isi

- [Kemampuan](#kemampuan)
- [Persyaratan](#persyaratan)
- [Instalasi](#instalasi)
- [Mulai menggunakan skill](#mulai-menggunakan-skill)
- [Workflow produksi](#workflow-produksi)
- [Story Registry dan anti-duplikasi](#story-registry-dan-anti-duplikasi)
- [Struktur repository dan workspace](#struktur-repository-dan-workspace)
- [Contoh prompt](#contoh-prompt)
- [Standar kualitas](#standar-kualitas)
- [Pengembangan dan pemecahan masalah](#pengembangan-dan-pemecahan-masalah)
- [Status versi 0.9.0](#status-versi-090)

## Kemampuan

| Area | Isi |
|---|---|
| Story Configuration Matrix | Pemilihan pola cerita, narasi, hook, karakter, konflik, kebaikan, transformasi, payoff dan elemen pelengkap |
| Story Pattern Library | 10 pola, termasuk balas budi langsung, balas budi bertahun-tahun kemudian, expectation reversal, pay it forward, generational kindness dan bittersweet closure |
| Narrative & Hooks | 5 struktur naratif, 12 jenis hook, curiosity loops, 10 emotional payoffs |
| Character & Conflict | 10 peran karakter, 16 arketipe, 22 konflik |
| Kindness Act Library | 34 mekanisme kebaikan, material maupun nonmaterial |
| Story Enrichment | 25 motif visual, 10 callback, 18 plot twist, reveal timing |
| Dialogue | Bahasa Indonesia percakapan alami dengan panjang giliran bicara yang bervariasi; konteks sosial, subteks, timing dan speaker |
| Cinematography | Visual bible, shot library, camera movement, continuity, storyboard, prompt gambar/video/audio dan editing |
| Quality Control | 10 kriteria penilaian berbobot, pemeriksaan kritis, revisi dan persetujuan |
| Story Registry | Riwayat permanen cerita lengkap yang disetujui sekaligus fingerprint premis/karakter |
| Production Workflow | 6 fase, 16 langkah, 4 approval gates; rencana sampai analytics |

**Prinsip utama:** kebaikan bermakna karena dampak dan timing-nya, bukan jumlah uangnya. Dalam balas budi jangka panjang, tunjukkan sebab-akibat: pertolongan kecil → perubahan segera → usaha dan pilihan penerima → perkembangan yang masuk akal → kesempatan membalas kebaikan. Kesuksesan tidak harus berarti menjadi kaya.

Default produksi (dapat diubah pengguna):

- Format: 9:16 vertikal, target 1080×1920.
- Durasi: sekitar 150 detik (rentang rencana 120–175 detik); boleh lebih pendek sesuai platform/model.
- Gaya: realistis sinematik, lokasi dan detail keseharian Indonesia, emosi tidak berlebihan.
- Bahasa: dokumen cerita/dialog/subtitle dalam bahasa Indonesia; prompt visual dalam bahasa Inggris, dengan dialog Indonesia ditulis verbatim.
- Narasi/voice-over: seperlunya; utamakan aksi, reaksi dan visual.
- Keluaran: 3–5 ide sebelum pengembangan cerita kecuali pengguna menentukan jumlah lain.

Durasi tersebut adalah default kreatif, bukan klaim batas terkini semua platform. Periksa ketentuan platform dan generator saat produksi.

## Persyaratan

- Agent yang mendukung format [Agent Skills](https://agentskills.io/) atau mampu membaca folder Markdown, JSON dan script.
- Akses baca/tulis ke workspace produksi yang persisten.
- Python 3.8+ untuk Story Registry (standard library saja; tidak membutuhkan `pip install`, API key atau layanan database).
- Git jika menggunakan `git clone`. Alternatif: unduh repository dan ekstrak.
- Alat image/video/audio generation dan editing hanya dibutuhkan untuk produksi media aktual. Skill tetap berguna dalam mode ideation/story-only/planning jika alat tersebut tidak tersedia.

Skill ini **bukan** model pembuat video, aplikasi web, atau layanan AI mandiri. Kemampuan merender video bergantung pada alat/izin yang dimiliki agent. Skill inti tidak terkunci pada provider/model tertentu.

## Instalasi

Clone repository:

```bash
git clone https://github.com/lowfatgeek/kindness-microdrama-indonesia.git
```

Folder skill yang perlu disalin adalah **`kindness-microdrama/`** di dalam repository (bukan hanya `SKILL.md`). Simpan seluruh referensi, template dan script agar tautan relatif tetap berfungsi.

### Instalasi per project

Contoh struktur untuk agent yang mendukung discovery skill. Jalankan dari direktori project/channel yang dituju, dengan `/path/to/` diganti lokasi clone sebenarnya. Pilih **satu** per agent yang digunakan.

**Codex**

```bash
mkdir -p .agents/skills
cp -R /path/to/kindness-microdrama-indonesia/kindness-microdrama .agents/skills/
```

**Claude Code**

```bash
mkdir -p .claude/skills
cp -R /path/to/kindness-microdrama-indonesia/kindness-microdrama .claude/skills/
```

**OpenCode**

```bash
mkdir -p .opencode/skills
cp -R /path/to/kindness-microdrama-indonesia/kindness-microdrama .opencode/skills/
```

Untuk pemasangan pada scope pengguna, lokasi yang lazim digunakan adalah `~/.agents/skills/` (Codex), `~/.claude/skills/` (Claude Code), atau `~/.config/opencode/skills/` (OpenCode). Sesuaikan dengan versi/config agent; lihat [dokumentasi Codex](https://developers.openai.com/codex/skills), [Claude Code](https://code.claude.com/docs/en/skills), dan [OpenCode](https://opencode.ai/docs/skills/).

Pada Windows PowerShell, gunakan `New-Item -ItemType Directory -Force` dan `Copy-Item -Recurse` dengan path yang sesuai, atau salin folder lengkap melalui File Explorer.

Penting: Jika sudah ada versi skill di tujuan, periksa atau cadangkan instalasi lama dan ganti folder skill secara utuh saat update. Jangan mencampur file dari versi berbeda. Jangan menghapus workspace cerita saat memperbarui skill.

### Hermes Agent atau agent lainnya

Ikuti konfigurasi discovery/import Agent Skills agent tersebut. Jika agent tidak mempunyai discovery otomatis, simpan clone di lokasi yang dapat dibaca agent dan mulai dengan instruksi eksplisit:

```text
Baca file /path/to/kindness-microdrama-indonesia/kindness-microdrama/SKILL.md
dan semua referensi yang diperlukan di folder skill tersebut.
Ikuti workflow kindness-microdrama. Gunakan folder workspace produksi
yang saya tentukan dan registry yang sudah ada, jika tersedia.
```

Cara tersebut juga dapat dipakai untuk troubleshooting ketika skill belum terdeteksi. `agents/openai.yaml` hanya metadata opsional khusus UI; instruksi utama tetap ada di `SKILL.md`.

## Mulai menggunakan skill

1. Tentukan satu folder **workspace channel**. Letakkan di luar folder instalasi skill, misalnya `~/kindness-channel/`.
2. Buka agent dari project/workspace tersebut, atau berikan path absolut agar agent tahu lokasi yang benar.
3. Untuk channel baru, instruksikan agent untuk menginisialisasi Story Registry. Untuk channel lama, minta agent menggunakan registry yang sudah ada, bukan membuat yang baru.
4. Pilih mode. Mulai dari 3–5 ide, lalu pilih salah satu untuk dikembangkan sampai screenplay. Agent akan meminta persetujuan cerita yang sudah lengkap.
5. Sesudah kamu benar-benar menyetujui screenplay tersebut, agent menyimpan cerita lengkap ke registry, memverifikasinya, dan melanjutkan visual planning apabila diminta.

Contoh permintaan pertama:

```text
Gunakan skill kindness-microdrama. Ini channel baru saya.
Workspace: /path/to/kindness-channel.
Inisialisasi registry, buat 5 ide cerita orisinal yang berbeda secara
premis dan karakter. Variasikan story pattern dan jangan meniru cerita
channel lain. Untuk sekarang berhenti setelah menampilkan ide.
```

Setelah memilih ide: minta sinopsis, beat sheet, screenplay lengkap, naturalisasi dialog, pemeriksaan kemiripan, dan evaluasi kualitas. Pemilihan ide **belum** merupakan persetujuan screenplay.

Pilihan mode yang tersedia:

| Mode | Hasil |
|---|---|
| Ideation | Konfigurasi dan beberapa opsi ide, perbandingan terhadap registry |
| Story-only | Sinopsis, beat sheet, screenplay, review; register jika disetujui |
| Production-plan | Visual bible, storyboard, shot list, prompt dan rencana editing; tidak mengklaim media sudah dibuat |
| Asset production | Generate image/video/audio jika alat dan otorisasi tersedia; inspect hasil |
| Editing | Susun timeline, subtitle, suara dan render jika alat tersedia |
| Publishing | Paket judul, deskripsi, caption, hashtag, cover brief; tidak otomatis upload |
| Retrospective | Analisis performa terukur dan hipotesis untuk produksi selanjutnya |

## Workflow produksi

### Balas budi dengan konflik moral — v0.8.0

Untuk ide baru SP-01, gunakan [Delayed Reciprocity with Moral Conflict](kindness-microdrama/references/moral-conflict.md) sebagai pola utama. Sepuluh pola tetap tersedia. Panduan waktu fleksibel mengikuti kebutuhan dialog dan jeda.

| Babak | Fokus | Contoh 150 detik |
|---|---|---|
| Kesulitan | A meminta sesuatu kepada B. Kekurangan dan dampaknya terungkap lewat percakapan. | 30 detik |
| Konflik moral | C mendesak B menolak. A nyaris pergi saat menyadari risiko yang ditanggung B. | 33 detik |
| Pertolongan | B tetap membantu, memenuhi kebutuhan mendesak dan membuka peluang. | 27 detik |
| Pembalikan | Usaha A membuahkan hasil. Bertahun-tahun kemudian B menghadapi krisis. | 27 detik |
| Balas budi | A menggunakan kemampuannya untuk mengatasi akar masalah B sambil menjaga martabatnya. | 33 detik |

Tambahkan bagian `moral_conflict` dari [scene-plan.json](kindness-microdrama/assets/scene-plan.json) ke salinan kerja bila diperlukan. Pertahankan `conflict_checks` untuk kedua periode. Sebelum persetujuan, periksa bukti di adegan bahwa keberatan C memengaruhi pilihan B, bantuan memiliki konsekuensi dan keberhasilan A masuk akal.

> Buat tiga ide Delayed Reciprocity. Variasikan permintaan A, alasan C menentang, risiko bagi B dan bentuk balas budi. Tunggu saya memilih sebelum menulis naskah.

### Kejelasan cerita v0.7.0

**Show the Emotion, Tell the Problem** menggabungkan dialog yang menjelaskan masalah dengan akting yang memperlihatkan emosi.

1. Perjelas hubungan tokoh utama sejak percakapan pertama melalui keputusan atau tindakan yang wajar.
2. Sebelum bantuan diberikan, biarkan tokoh yang kesulitan menceritakan hambatan, dampak konkret dan apa yang ia takutkan.
3. Dalam cerita balas budi, lakukan pemeriksaan yang sama ketika penolong lama menghadapi masalah baru. Jaga kejutan tentang cara bantuan diberikan.
4. Catat nomor adegan dan kutipan dialog dalam `conflict_checks` di [scene-plan.json](kindness-microdrama/assets/scene-plan.json). Perbaiki bagian yang masih samar sebelum meminta persetujuan naskah.

Sejak v0.6.1, hanya remaja dan orang dewasa yang boleh tampil atau berpartisipasi, termasuk dalam kilas balik, foto, suara dan peran latar. Tentukan usia per periode. Ini preferensi produksi channel.

Contoh perintah

> Tulis drama balas budi dalam dua periode. Setelah naskah, tunjukkan dialog yang menjelaskan hubungan, masalah dan dampak di tiap periode sebelum pertolongan datang.

### Produksi visual v0.7.0 — Storyboard-First

1. Setelah naskah disetujui dan dicatat, buat referensi karakter serta lokasi. Isi [continuity.json](kindness-microdrama/assets/continuity.json) di folder episode. Catat arah kamera, cahaya, periode, ciri unik dan perubahan properti.
2. Susun shot bertanda waktu. Pilih level per klip sesuai [panduan multishot](kindness-microdrama/references/hybrid.md). Gunakan Level 2 secara default.
3. Simpan master sheet. Pilih panel yang sesuai untuk tiap shot dan cek tangan, posisi, jumlah serta pemilik objek sesuai [panduan kontinuitas](kindness-microdrama/references/continuity-locks.md).
4. Salin [generation.json](kindness-microdrama/assets/generation.json) per klip. Petakan berkas ke slot model, tulis prompt Inggris dengan dialog Indonesia persis sesuai naskah, hitung ulang panjang setelah referensi terpasang. Tandai batas yang belum terverifikasi.
5. Minta persetujuan visual sebelum render. Periksa frame awal dan akhir, perpindahan objek, emosi saat suara dimatikan, dan sinkronisasi bibir.

#### Pemilihan referensi per klip

| Level | Referensi yang dikirim bersama prompt video | Kapan dipakai |
|---|---|---|
| 1 · Direct | Karakter terlihat dan lokasi relevan | Aksi sederhana tanpa gambar storyboard |
| 2 · Standard (default) | Karakter terlihat dan storyboard | Dialog, reaksi, pembuka emosional |
| 3 · Enhanced | Level 2 ditambah properti atau lokasi yang diperlukan | Perubahan objek, perpindahan tangan, gerak kamera yang memperlihatkan ruang baru |

Untuk Level 2 dan 3, buat satu storyboard per generate dengan satu panel per shot. Perubahan ekspresi dalam shot ditulis di prompt video. Periksa storyboard sebelum render. Pisahkan input pembuat storyboard (`board_references`) dari input video (`references`). Catat alasan penghilangan aset di `excluded_references`. Sesuaikan ulang nomor slot setelah seleksi.

Contoh perintah di Codex

> Gunakan kindness-microdrama v0.9.0. Uji Scene 01 tanpa render. Tulis percakapan dahulu, lalu perkirakan waktu dua close-up berdasarkan tempo dan jeda. Buat rencana storyboard dua panel dan pisahkan daftar referensi storyboard dari video. Jelaskan level pilihan, tampilkan prompt multishot, hitung karakter dan periksa kontinuitas.

### Perubahan v0.2.0
Setelah sinopsis, isi [scene plan](kindness-microdrama/assets/scene-plan.json) mengikuti [panduan emosi dan kontinuitas](kindness-microdrama/references/emotion-continuity.md). Daftarkan seluruh tokoh dan varian usia, tentukan ekspresi E1–E5, tujuan dan risiko per adegan. Sebelum Gate 1 periksa pembuka tanpa suara di tingkat rancangan, dialog bermakna ganda, kebocoran kejutan dan perpindahan properti. Kegagalan pemeriksaan wajib memicu revisi meski skor tinggi. Saat aset tersedia ulangi pemeriksaan pada hasil nyata.


```mermaid
flowchart TD
    A[Temukan workspace dan baca registry] --> B[Riset dan konfigurasi cerita]
    B --> C[Ide dan cek kemiripan]
    C --> D[Sinopsis, beat sheet, screenplay]
    D --> E[Review kualitas dan cek ulang]
    E --> F{Gate 1: cerita disetujui?}
    F -->|Revisi| D
    F -->|Ya| G[Simpan cerita lengkap dalam registry]
    G --> H[Visual bible, storyboard, reference images]
    H --> I{Gate 2: visual disetujui?}
    I -->|Revisi| H
    I -->|Ya| J[Video prompts dan produksi aset]
    J --> K{Gate 3: aset disetujui?}
    K -->|Perbaiki| J
    K -->|Ya| L[Editing, sound, subtitle, final QC]
    L --> M{Gate 4: video disetujui?}
    M -->|Revisi| L
    M -->|Ya| N[Paket publikasi]
    N --> O[Analytics dan evaluasi setelah publikasi]
```

### Enam fase, 16 langkah

| Fase | Langkah | Output utama |
|---|---|---|
| 1. Story Development | 1. Research | Referensi teknik dan batasan; sumber, bukti dan keterbatasan jika diriset |
| | 2. Story Configuration | Pattern, narrative structure, hook, conflict, act, payoff, karakter dan setting |
| | 3. Ideation | Opsi ide, novelty review, pilihan pengguna |
| | 4. Outline | Sinopsis, beat sheet bertiming, impact bridge |
| | 5. Screenplay | Adegan, tindakan, dialog, ending, durasi |
| | 6. Critic & Revision | Review kriteria kualitas + cek registry; **Gate 1: Story Lock** |
| 2. Pre-Production | 7. Visual Bible | Karakter, wardrobe, environment, props, audio/visual style |
| | 8. Storyboard & Shot List | Shot terukur, blocking, continuity ledger |
| | 9. Reference Images | Prompt dan aset referensi bila tersedia; **Gate 2: Visual Lock** |
| 3. Production | 10. Generation Prompts | Prompt Inggris, dialog Indonesia, audio plan |
| | 11. Generate Assets | Klip gambar/video/audio aktual jika ada izin dan alat |
| | 12. Shot QC | Inspeksi identitas, gerak, lip sync, kontinuitas; **Gate 3: Asset Approval** |
| 4. Post-Production | 13. Editing | Timeline, cuts, SFX, musik, subtitle |
| | 14. Final QC | Review render final; **Gate 4: Final Video Approval** |
| 5. Distribution | 15. Publishing Package | Opsi judul, caption, deskripsi, hashtag, cover, pengungkapan fiksi AI |
| 6. Learning | 16. Analytics | Performa aktual, pengamatan, pembelajaran untuk episode berikutnya |

### Approval gates

- **Gate 1 — Story Lock:** kamu menyetujui **cerita/screenplay lengkap**, bukan hanya ide. Agent segera mencatat versi yang disetujui ke registry dan menyimpan ID/version di project status.
- **Gate 2 — Visual Lock:** visual bible, storyboard dan keputusan referensi dikunci sebelum produksi video penuh. Dalam planning-only mode, bedakan referensi yang direncanakan dengan referensi yang benar-benar dihasilkan.
- **Gate 3 — Asset Approval:** hanya aset yang benar-benar telah dihasilkan, diinspeksi, dan disetujui yang boleh disebut approved. Tahap ini tertunda bila media belum tersedia.
- **Gate 4 — Final Video Approval:** video hasil render telah diperiksa dan disetujui. Publikasi tetap memerlukan otorisasi terpisah.

Jika revisi mengubah cerita yang sudah dikunci, ulangi Gate 1, simpan revisi yang disetujui di Story ID yang sama, dan buka kembali gate downstream yang terdampak. Approval bukan formalitas: ia menghindari produksi aset dari cerita yang belum matang. Tidak ada pemakaian layanan berbayar atau upload otomatis tanpa izin pengguna.

Detail: [workflow.md](kindness-microdrama/references/workflow.md).

## Story Registry dan anti-duplikasi

Registry merupakan riwayat permanen **per channel**, bukan sekadar daftar judul/video terbit. File kanonik:

```text
<channel-workspace>/story_registry/registry.json
```

### Apa yang dicatat?

- Story ID unik, waktu persetujuan, versi dan wording persetujuan pengguna.
- Judul, premis, setting, story pattern, narrative structure, hook.
- Konflik awal/masa depan, kindness act, impact bridge, transformasi, time gap dan payoff.
- Twist, motif, callback jika digunakan.
- Profil seluruh karakter utama: peran, arketipe, umur, pekerjaan, hubungan, sifat, tujuan, latar belakang, perjalanan hidup dan ciri pembeda.
- Sinopsis, beat sheet, screenplay/dialog **lengkap**, quality review dan novelty review.

Hanya cerita lengkap yang **secara eksplisit disetujui pengguna** yang masuk registry, termasuk cerita yang belum diproduksi atau belum dipublikasikan. Draft, pilihan ide, hasil score otomatis, dan riset referensi tidak masuk. Revisi yang disetujui menambah versi pada Story ID yang sama; versi lama tidak dihapus.

### Dua lapisan pemeriksaan kemiripan

1. **Semantic review oleh agent**: membaca fingerprint seluruh versi yang sudah disetujui, membandingkan premis, hubungan karakter, konflik, mekanisme bantuan, impact bridge, perjalanan hidup, pengungkapan dan payoff. Bandingkan juga ide satu batch.
2. **Automated preflight**: script Python memeriksa overlap leksikal pada beberapa field utama dan fingerprint karakter, serta mendeteksi kandidat identik. Saat menyimpan, pemeriksaan ulang dilakukan di dalam write lock sebelum atomic write.

Mengganti judul, nama karakter, dialog atau lokasi saja bukan konsep baru. Namun, elemen generik seperti profesi guru, pedagang, konflik ekonomi atau memberi makanan boleh digunakan kembali jika kombinasi dan eksekusinya benar-benar berbeda.

Preflight adalah guardrail konservatif, **bukan detektor semantik sempurna**. Parafrase/sinonim dapat terlewat dan false positive mungkin terjadi. Agent tetap wajib membaca semua riwayat relevan, menjelaskan perbedaan yang substansial, dan tidak mengakali flag dengan mengganti kata saja.

### Registry lintas agent

Codex, Claude Code, OpenCode atau Hermes dapat melanjutkan produksi dari registry yang sama bila semuanya memakai **path workspace yang sama** dan memiliki akses baca/tulis. Tidak ada sinkronisasi cloud bawaan. Jika agent berada pada perangkat berbeda, kelola shared filesystem atau backup/sinkronisasi secara teratur; hindari dua salinan independen yang ditulis bersamaan.

Jangan menginisialisasi registry baru saat melanjutkan channel lama. Jika riwayat tidak ditemukan, minta lokasi yang benar. Jangan simpan registry atau media episode privat ke repository skill publik; simpan pada workspace pengguna.

### Perintah manual (opsional)

Biasanya agent menjalankan script ini otomatis. Contoh berikut menggunakan shell Bash; ganti path dengan lokasi absolut yang sebenarnya. Workspace harus sudah berupa direktori.

```bash
SCRIPT="/path/to/kindness-microdrama-indonesia/kindness-microdrama/scripts/story_registry.py"
WORKSPACE="/path/to/kindness-channel"
mkdir -p "$WORKSPACE"  # hanya untuk channel baru
python3 "$SCRIPT" init --workspace "$WORKSPACE"  # channel baru saja
python3 "$SCRIPT" list --workspace "$WORKSPACE"
```

Gunakan file kandidat berformat [story-candidate.json](kindness-microdrama/assets/story-candidate.json) yang diisi agent. Periksa kemiripan:

```bash
CANDIDATE="/path/to/episode/01_story/story_candidate.json"
python3 "$SCRIPT" check --workspace "$WORKSPACE" --candidate "$CANDIDATE"
```

Simpan cerita final **hanya setelah persetujuan eksplisit pengguna**. Masukkan wording persetujuan yang sebenarnya, bukan contoh/dummy:

```bash
python3 "$SCRIPT" approve --workspace "$WORKSPACE" \
  --candidate "$CANDIDATE" --approval "$ACTUAL_USER_APPROVAL"
```

Lihat riwayat Story ID dari hasil registrasi:

```bash
python3 "$SCRIPT" show --workspace "$WORKSPACE" --story-id "$STORY_ID"
```

Untuk revisi cerita yang sama, tambahkan `--revise-story "$STORY_ID"` pada perintah `check` dan `approve`. Jangan gunakan opsi ini untuk cerita baru.

| Exit code | Arti |
|---|---|
| 0 | Operasi berhasil atau tidak ditemukan strong match otomatis; semantic review tetap wajib |
| 1 | Input/registry/operasi bermasalah; jangan mengklaim data tersimpan |
| 2 | Kemiripan terdeteksi; selesaikan konflik sebelum approval/registrasi |

Script menggunakan JSON UTF-8, ID unik, hash konten, local write lock, dan atomic replacement. Setelah penulisan, data dibaca ulang. Jika lock tertinggal karena proses gagal, periksa apakah ada writer aktif dan pulihkan data dengan hati-hati; jangan asal menghapus lock. Buat backup pengguna secara berkala.

Baca spesifikasi lengkap di [story-registry.md](kindness-microdrama/references/story-registry.md).

## Struktur repository dan workspace

### Repository skill

```text
kindness-microdrama-indonesia/
├── README.md
└── kindness-microdrama/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── references/
    │   ├── story-matrix.md
    │   ├── characters-conflicts-kindness.md
    │   ├── story-enrichment.md
    │   ├── emotion-continuity.md
    │   ├── dialogue.md
    │   ├── cinematography.md
    │   ├── quality-rubric.md
    │   ├── workflow.md
    │   ├── story-registry.md
    │   └── research-benchmarks.md
    ├── assets/
    │   ├── icon.svg
    │   ├── scene-plan.json
    │   ├── story-candidate.json
    │   ├── project-status.json
    │   └── shot-list.json
    └── scripts/
        └── story_registry.py
```

[SKILL.md](kindness-microdrama/SKILL.md) adalah entry point. Referensi dibaca secara progresif sesuai tahapan produksi.

### Workspace produksi (dibuat saat digunakan)

```text
kindness-channel/
├── story_registry/
│   └── registry.json
└── episodes/
    └── episode-001/
        ├── project_status.json
        ├── 01_story/
        │   ├── story_config.json
        │   ├── story_ideas.md
        │   ├── synopsis.md
        │   ├── beat_sheet.md
        │   ├── screenplay.md
        │   ├── story_candidate.json
        │   └── story_quality_review.md
        ├── 02_visual_bible/
        ├── 03_storyboard/
        ├── 04_prompts/
        ├── 05_assets/
        ├── 06_post_production/
        ├── 07_publishing/
        └── 08_analytics/
```

Direktori/berkas hanya dibuat sesuai scope yang diminta dan artefak aktual. Jangan membuat file media kosong untuk berpura-pura hasil sudah diproduksi. `project_status.json` memungkinkan sesi baru melanjutkan tahap dan gate terakhir.

## Contoh prompt

**Ide delayed reciprocity**

```text
Gunakan kindness-microdrama di workspace /path/to/kindness-channel.
Baca seluruh registry. Buat 5 ide delayed reciprocity: kebaikan kecil
hari ini, dibalas beberapa tahun kemudian setelah penerima mendapat
kesempatan dan berkembang. Variasikan karakter, konflik dan jenis
kebaikannya; jangan selalu tentang orang miskin yang menjadi kaya.
Durasi target 150 detik. Berhenti setelah ide.
```

**Kembangkan screenplay**

```text
Saya pilih ide nomor 3. Kembangkan sinopsis, beat sheet, screenplay
lengkap, dialog sehari-hari yang natural, dan quality review.
Cek kemiripan dengan registry. Berhenti pada Gate 1 untuk saya review.
```

**Persetujuan cerita**

```text
Saya menyetujui screenplay lengkap versi terakhir ini. Simpan cerita
lengkap ke Story Registry sesuai skill dan beritahu Story ID/version.
```

Kirim persetujuan seperti ini hanya ketika kamu memang telah membaca dan setuju dengan screenplay.

**Rencana visual tanpa biaya generasi**

```text
Lanjutkan cerita yang sudah disetujui ke visual bible, storyboard,
shot list dan image/video prompts untuk format 9:16. Prompt visual
dalam bahasa Inggris; semua dialog tetap dalam bahasa Indonesia.
Untuk sekarang planning-only, jangan generate aset atau memakai API berbayar.
```

**Episode berikutnya dari agent lain**

```text
Gunakan skill kindness-microdrama. Lanjutkan channel di workspace
/path/to/kindness-channel yang sama. Baca registry semua cerita lama.
Buat 5 ide baru lintas story pattern dengan premis, kombinasi karakter,
kindness act dan payoff yang benar-benar berbeda.
```

## Standar kualitas

Story Quality Rubric menilai hook (14%), originality (8%), causal logic (13%), character development (8%), pacing/curiosity (10%), emotional payoff (17%), dialogue authenticity (10%), visual storytelling (8%), cultural authenticity (7%), dan production feasibility (5%). Rating 0–5 per kriteria; nilai kelulusan rencana ≥85/100 dan hook, causal logic, payoff masing-masing minimal 4/5. Hard checks tetap wajib; skor tinggi bukan jaminan viral atau persetujuan pengguna.

**Natural Conversational Dialogue** berlaku mulai v0.6.0. Tulis percakapan utuh sebelum menentukan durasi shot. Biasanya satu giliran bicara berisi 10–25 kata dan boleh mencakup 2–3 kalimat. Reaksi singkat tetap wajar. Tambahkan jeda atau pengulangan hanya jika mendukung emosi. Jangan letakkan koma tepat sebelum kata terakhir dalam setiap kalimat dialog.

> Bu, mulai besok Ibu jangan jualan di sini lagi ya.

> Lho, memangnya saya salah apa ya Mas? Saya kan cuma jualan di sini, nggak ganggu siapa-siapa.

Gunakan tempo bicara, jeda dan reaksi untuk menentukan durasi. Jika satu giliran melebihi batas klip, bagi di jeda alami dan jaga dialog yang sudah disetujui. Lihat [panduan dialog](kindness-microdrama/references/dialogue.md).

Contoh perbaikan lain

- Kaku: “Yang paling murah yang mana, Pak?”
- Natural: “Yang paling murah yang mana ya Pak?”
- Kaku: “Nggak, Ibu udah makan.”
- Natural: “Nggak kok, Ibu udah makan.”

Gunakan partikel secara wajar sesuai umur, hubungan, situasi, dan emosi; jangan dipaksakan pada setiap kalimat. Hindari dialog yang menjelaskan ulang aksi yang sudah terlihat atau menutup cerita dengan ceramah.

Utamakan cerita fiksi orisinal, konteks lokal, martabat karakter, perkembangan yang masuk akal, audio/visual yang konsisten, dan ending yang earned. Ungkapkan bahwa karya merupakan fiksi/generasi AI sesuai konteks. Gunakan aset dan musik original atau berlisensi; jangan menyalin script, karakter, urutan cerita khas atau visual dari channel inspirasi.

Referensi: [dialogue.md](kindness-microdrama/references/dialogue.md), [quality-rubric.md](kindness-microdrama/references/quality-rubric.md), [cinematography.md](kindness-microdrama/references/cinematography.md).

## Pengembangan dan pemecahan masalah

| Masalah | Tindakan |
|---|---|
| Skill tidak ditemukan oleh agent | Periksa lokasi folder dan nama `kindness-microdrama/SKILL.md`; gunakan instruksi baca file absolut jika perlu |
| Registry tidak ditemukan | Temukan lokasi workspace lama; init hanya untuk channel baru |
| Agent tidak bisa menulis file | Berikan akses ke workspace; jangan mengklaim data telah disimpan |
| Story candidate ditolak | Periksa field wajib, profil karakter, kemiripan, dan novelty review; revisi secara substansial |
| Ingin merevisi cerita yang sudah disetujui | Reopen Gate 1, gunakan Story ID lama, simpan versi baru setelah disetujui |
| Generator gambar/video tidak tersedia | Pilih planning-only dan simpan prompt; jangan mengklaim aset telah dihasilkan |
| Berpindah komputer/agent | Pindahkan atau akses workspace/registry yang sama; verifikasi histori sebelum ideasi |

Saat memperbaiki skill, modifikasi referensi yang relevan dan/atau `SKILL.md`, pertahankan portabilitas, validasi template serta script, dan uji pada workspace terpisah. Jangan memakai registry channel produksi sebagai tempat data tes.

## Status versi 0.9.0

Versi ini menambahkan [uji dialog tanpa petunjuk visual](kindness-microdrama/references/dialogue.md#dialogue-only-test) sebelum Gate 1. Baca percakapan tanpa arahan adegan. Apakah pendengar bisa memahami masalah, keputusan, syarat bantuan, dan hasilnya? Ulangi pemeriksaan setelah lompatan waktu. Catat bukti dari naskah dan perbaiki bagian yang masih ambigu.

Gunakan partikel sesuai maksud tokoh. Misalnya, “Loh katanya kamu sudah diterima kerja di bengkel AC?” menyampaikan rasa heran sekaligus memperjelas kabar yang pernah didengar tokoh.

Registry versi sebelumnya telah melalui validasi struktur dan smoke test script registry menggunakan data sintetis (inisialisasi, penyimpanan, deteksi duplikasi, revisi, dan write lock). Belum diuji melalui produksi cerita/video nyata end-to-end pada seluruh agent yang disebutkan.

Rencana iterasi berikutnya:

1. **Creative Test:** uji variasi ide, alur, hook, payoff dan dialog.
2. **Production Test:** uji visual bible, continuity, storyboard dan prompt model yang dipakai.
3. **Originality Test:** jalankan sesi baru dengan registry terisi; verifikasi bahwa ide dan karakter tidak diulang.
4. Revisi framework berdasarkan temuan konkret untuk iterasi berikutnya.

Instruksi, batasan model, dan workflow dapat dikembangkan sesuai hasil pengujian. Tidak ada jaminan performa viral.

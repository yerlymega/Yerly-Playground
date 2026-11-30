---
name: vibe-git-pr
description: >-
  Pull Request deep inspection, diff auditing, CI status check, and mergeability analysis mode.
  Use when Yerly asks to review open Pull Requests, inspect the diff of a PR branch,
  verify mergeability status, or evaluate code review comments.
---

# /vibe-git-pr — Pull Request Deep Inspection & Diff Audit Mode

> **Mode:** Pull Request Forensics, Diff Safety Auditing & CI Gate Evaluation  
> **Enterprise Standard:** Bank Mega Code Review Standard / GitHub CLI (`gh`) Protocol  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-git-pr`

---

## 1. Visi & Filosofi Audit Pull Request Berdaya Uji Tinggi

Pull Request (PR) adalah gerbang pertahanan terakhir sebelum perubahan menyatu ke cabang utama (`master`). Review yang hanya membaca sekilas (*LGTM tanpa bukti*) adalah sumber utama regresi di production.

`/vibe-git-pr` melakukan inspeksi menyeluruh terhadap PR dengan **penghitungan blast radius diff, audit CI checks, deteksi penghapusan berbahaya, dan taksonomi review berbasis bukti**.

```
┌─────────────────────────────────────────────────────────────┐
│                       PR AXIOM                              │
│  "Every line of diff must justify its existence. High blast │
│   radius PRs require explicit architectural verification."  │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Ingesti PR & Formula Skor Blast Radius ($BR_{\text{PR}}$)

Setiap PR dievaluasi dampaknya terhadap stabilitas codebase sebelum disetujui:

$$BR_{\text{PR}} = (N_{\text{files}} \times 2.0) + (N_{\text{deletions}} \times 1.5) + (N_{\text{critical}} \times 5.0)$$

### Parameter Pembobotan:
- $N_{\text{files}}$: Jumlah berkas yang disentuh dalam PR.
- $N_{\text{deletions}}$: Jumlah baris yang dihapus (mengecek potensi hilangnya kode rekan).
- $N_{\text{critical}}$: Jumlah berkas kritis (Root config, Base Screen, Auth Keywords, Object Repository).

| Rentang Skor ($BR_{\text{PR}}$) | Kategori Risiko | Tindakan Review AI Yerly |
| :---: | :---: | :--- |
| **$\le 10$** | **Low Risk** | Review otomatis sintaks, verifikasi CI, rekomendasi merge cepat. |
| **$11 \dots 25$** | **Medium Risk** | Analisis dependency tree, cek efek samping pada modul tetangga. |
| **$> 25$** | **High / Blocker** | Evaluasi komprehensif, uji di isolated worktree, wajib konfirmasi Yerly! |

---

## 3. Taksonomi Temuan Review Codebase (Severity Taxonomy)

Temuan audit PR dikelompokkan ke dalam 3 level ketat:

```mermaid
flowchart TD
    D["Analisis Diff PR (gh pr diff)"] --> S1{"Ada Pelanggaran Kritis?<br/>(PII Bocor, Broken .meta, API Fiktif)"}
    S1 -- Ya --> B["🔴 BLOCKER<br/>PR Ditolak: Wajib Diperbaiki Sebelum Merge"]
    S1 -- Tidak --> S2{"Ada Anti-Pattern?<br/>(Hardcoded delay, XPath Rapuh)"}
    S2 -- Ya --> W["🟡 WARNING<br/>Peringatan: Berpotensi Flaky / Regresi"]
    S2 -- Tidak --> N["🟢 NIT / CLEAN<br/>Saran Minor / Siap Disetujui"]
```

### 1. BLOCKER (P0) — Menolak Merge Otomatis
- Ditemukan data PII nasabah riil (nomor rekening asli, NIK, CVV, password).
- Berkas `.groovy` baru tanpa pasangan file pendamping `.groovy.meta`.
- Penggunaan API fiktif `KeywordUtil.logWarn` atau `KeywordUtil.logWarning`.
- Ketidakseimbangan kurawal Groovy (`depth != 0`).
- Penghapusan tanpa sengaja terhadap kode atau locator yang dipakai modul lain.

### 2. WARNING (P1)
- Penggunaan `Mobile.delay()` statis alih-alih dynamic polling (`waitForElementPresent`).
- Pemakaian XPath absolut panjang `//hierarchy/...[n]` alih-alih Accessibility ID.
- Test case tidak memiliki assertion yang jelas di langkah akhir.

### 3. NIT (P2)
- Ketidakkonsistenan penamaan variabel atau camelCase.
- Komentar usang atau whitespace tidak rapi.

---

## 4. Alur Kerja Pemeriksaan PR via GitHub CLI (`gh`)

```bash
# 1. Pastikan routing akun GitHub benar
gh auth switch -u MuchoRio

# 2. Ambil informasi detail PR
gh pr view <pr_number> --json number,title,author,headRefName,baseRefName,mergeable

# 3. Periksa status CI pipeline
gh pr checks <pr_number>

# 4. Ambil dan audit seluruh diff
gh pr diff <pr_number> > /tmp/pr_diff.patch
```

---

## 5. Checklist Delivery /vibe-git-pr

```markdown
[ ] Informasi PR (title, author, source branch, target branch) terdokumentasi.
[ ] Seluruh status CI (GitHub Actions) hijau (PASS).
[ ] Skor Blast Radius dihitung dan dicantumkan dalam ringkasan review.
[ ] Temuan diklasifikasikan dengan jelas (BLOCKER / WARNING / NIT).
[ ] Tidak ada file .meta atau script rekan tim yang terhapus secara diam-diam.
```

---
*Enterprise Git Integrity Assurance — Yerly*

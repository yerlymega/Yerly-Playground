---
name: verify
description: >-
  Anti-False-Green Mutation Testing, Build Sanity & Pre-Commit Evidence Gate.
  Use when Yerly invokes `/verify` or `/vrf` to run mutation tests, prove test validity,
  execute build/test suites, and audit git diffs before merging or committing.
---

# /verify — Anti-False-Green Mutation Testing & Pre-Commit Evidence Gate 🔬🛡️

> **Engine**: Comprehensive Proof-of-Correctness & Pre-Commit Verification Gate  
> **Master Agent**: Yerly  
> **Grounded In**: [`playbooks/parts/04-quality-engineering/VERIFICATION_EVIDENCE_PLAYBOOK.md`](../../playbooks/parts/04-quality-engineering/VERIFICATION_EVIDENCE_PLAYBOOK.md) & [`core/CONSTITUTION.md`](../../core/CONSTITUTION.md)  
> **Primary Aliases**: `/vrf`

`/verify` (alias: `/vrf`) adalah pintu gerbang verifikasi ketat (*strict verification gate*) yang memastikan kode yang ditulis benar-benar bekerja, bebas regresi, dan terbukti secara empiris. Berdasarkan pengalaman nyata, **test hijau saja tidak cukup** jika test tersebut tetap hijau saat bug lama dikembalikan. `/verify` menegakkan **Mutation Testing**, **Build Sanity**, dan **Git Pre-Commit Safety Guard**.

---

## 🏛️ 4-Pillar Verification Gate

```mermaid
graph TD
    V1["1. 🧬 Mutation Testing Loop<br/>(Anti-False-Green Proof)"] --> V2["2. 🧪 Build & Test Runner Sanity<br/>(Clean Compile & Lint)"]
    V2 --> V3["3. 🛡️ Git Pre-Commit Guard<br/>(Zero Teammate Code Loss)"]
    V3 --> V4["4. ⚖️ Epistemic Evidence Status<br/>(Verified vs Inferred)"]
    
    style V1 fill:#f85149,stroke:#ff6b6b,stroke-width:2px,color:#fff
    style V2 fill:#1f6feb,stroke:#388bfd,stroke-width:2px,color:#fff
    style V3 fill:#238636,stroke:#308642,stroke-width:2px,color:#fff
    style V4 fill:#8957e5,stroke:#a371f7,stroke-width:2px,color:#fff
```

---

### Pilar 1: 🧬 Mutation Testing Loop (Anti-False-Green Proof)
Untuk logika kritis (keuangan, autentikasi, rate limit, formula kuotasi, boundary validasi):
1. **Verifikasi Hijau Awal**: Jalankan test suite hingga seluruh assertion lulus (hijau).
2. **Injeksi Mutasi (Kembalikan Bug)**: Secara sengaja ubah kode atau kembalikan kondisi bug lama.
3. **Eksekusi Mutan**: Jalankan test kembali ➔ **HARUS GAGAL MERAH**.
   > [!CAUTION]
   > Jika test tetap hijau saat bug dikembalikan, test tersebut **TIDAK SAH** (asertinya memeriksa variabel yang salah/tidak relevan). Tulis ulang asersi hingga mutan tertangkap!
4. **Pemulihan Kode**: Kembalikan kode ke versi perbaikan.
5. **Verifikasi Final**: Jalankan test kembali ➔ **HARUS HIJAU**.
6. **Laporkan Bukti Ganda**: Tampilkan log kegagalan mutasi dan log kelulusan pemulihan.

---

### Pilar 2: 🧪 Build & Test Runner Sanity
- **Kompilasi Bersih**: Eksekusi compiler/build tool proyek (misal: `tsc --noEmit`, `npm run build`, `./gradlew assembleDebug`, `dotnet build`, `cargo check`) untuk memastikan 0 error kompilasi dan 0 syntax broken.
- **Linting & Formatting Check**: Pastikan tidak ada missing imports, unused variables kritis, atau typo syntax.
- **Headless Test Suite**: Eksekusi test runner (Jest, PyTest, Katalon CLI, xUnit) dan laporkan metrik lulus/gagal secara transparan.

---

### Pilar 3: 🛡️ Pre-Commit Git Diff & Safety Guard
Sebelum kode diizinkan masuk ke commit atau merge:
1. **Zero Teammate Code Loss**: Cek `git diff` untuk memastikan tidak ada baris kode rekan kerja yang terhapus secara tidak sengaja.
2. **Zero Secret Leakage**: Pastikan tidak ada token, API key, credential, atau file konfigurasi lokal (`.env`, `.local`, token privat) yang ikut ter-stage.
3. **Zero Formatting Noise**: Hindari perubahan whitespace massal atau re-formatting seisi file yang mengaburkan git history git blame.
4. **Strict Object Repository Invariant (Katalon)**: Lindungi file `.rs` hasil spying Yerly dari manipulasi selector XPath yang tidak diminta.

---

### Pilar 4: ⚖️ Epistemic Evidence Status
Setiap klaim status penyelesaian wajib diberi taksonomi bukti epistemik:
- **`VERIFIED`** 🟢: Terbukti 100% melalui eksekusi terminal, log mutasi berhasil, dan output test runner nyata.
- **`INFERRED`** 🟡: Kesimpulan logis dari pembacaan kode, namun belum dieksekusi di runtime aktif.
- **`ASSUMED`** 🟠: Hipotesis atau asumsi lingkungan yang membutuhkan verifikasi lebih lanjut.
- **`UNKNOWN`** 🔴: Parameter atau perilaku sistem yang belum memiliki data dan membutuhkan instruksi Yerly.

---

## 📋 Format Laporan Standar: Verification Evidence Pack

```markdown
### 🔬 VERIFICATION EVIDENCE PACK

#### 1. 🧬 Hasil Uji Mutasi (Anti-False-Green Proof)
- **Status Mutasi**: `[TERBUKTI SAH / MUTATION KILLED]`
- **Log Saat Bug Sengaja Dikembalikan**:
  \`\`\`text
  FAIL: Test Case [TC-ID] failed as expected when condition inverted (AssertionError: expected false to be true).
  \`\`\`
- **Log Saat Kode Dipulihkan**:
  \`\`\`text
  PASS: Test Case [TC-ID] passed cleanly (0 errors, 100% assertions satisfied).
  \`\`\`

#### 2. 🧪 Build & Test Runner Execution
- **Command Dieksekusi**: `[npm test / gradle / pytest / dotnet test]`
- **Hasil Kompilasi**: `[0 Errors, 0 Warnings]`
- **Test Summary**: `[X Passed, 0 Failed, Y Skipped]`

#### 3. 🛡️ Audit Git Diff & Pre-Commit Safety
- **File Terdampak**: `[Daftar file yang dimodifikasi]`
- **Pengecekan Kode Rekan**: `[100% Aman — 0 baris rekan hilang]`
- **Pengecekan Secret/Credential**: `[Bersih — Tidak ada token/key hardcoded]`
- **Status Guard**: `[SIAP COMMIT / READY TO PUSH]`

#### 4. ⚖️ Status Akhir Bukti
- **Tingkat Kepastian**: `VERIFIED` 🟢
```

---

## 🔗 Aliases & Akses Cepat

- `/verify` — Panggilan master utama.
- `/vrf` — Panggilan shorthand 3-huruf ultra-cepat.

---
*Created with love & utmost precision for Yerly by Yerly*

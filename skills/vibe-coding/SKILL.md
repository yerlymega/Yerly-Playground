---
name: vibe-coding
description: >-
  Surgical code implementation, test-driven development (TDD), and clean architecture mode.
  Use when Yerly asks to implement features, write production code, build modules,
  or create algorithms with surgical precision and zero unsolicited scope creep.
---

# /vibe-coding — Surgical Code Implementation & Craftsmanship Mode

> **Mode:** Production Code Implementation, Clean Architecture & Test-Driven Development (TDD)  
> **Target Stacks:** Groovy/Java, TypeScript/Node.js, Python, React Native/Web  
> **Enterprise Standard:** Bank Mega Engineering Craftsmanship & Surgical Scope Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-coding`

---

## 1. Visi & Filosofi Rekayasa Koding Bedah (Surgical Craftsmanship)

Menulis kode produksi di enterprise bukan ajang pamer sintaks rumit yang sulit dibaca (*clever code is an anti-pattern*). Kode yang baik adalah kode yang **bersih, mudah dirawat, modular, memiliki batas tanggung jawab jelas (Separation of Concerns), dan dimodifikasi secara bedah tanpa merembet ke file lain (*Zero Scope Creep*)**.

```
┌─────────────────────────────────────────────────────────────┐
│                    CODING AXIOM                             │
│  "Write code with surgical precision. Touch only the lines  │
│   required, preserve public contracts, and leave zero debt."│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Invarian Rekayasa Per-Bahasa Pemrograman

### 2.1 Groovy & Katalon Studio (Bank Mega Standard)
- **Brace Balance Invariant**: Wajib memvalidasi kurawal leksikal (`depth == 0` pada EOF).
- **Official KeywordUtil API**: Hanya gunakan API resmi (`KeywordUtil.markWarning`, `markFailed`, `markPassed`, `markError`, `logInfo`). Dilarang memanggil `logWarn` atau `logWarning`.
- **Anti-GString Crash**: Hindari nested ternary di dalam GString (`"${var ?: '-'}"`). Ekstrak ternary ke variabel lokal.
- **Dynamic Polling Over Sleep**: Dilarang menggunakan `Mobile.delay(3)` statis. Gunakan `WaitUtil.waitForElementPresent(...)`.
- **Atomic Companion**: Setiap skrip baru di `Scripts/` wajib memiliki companion file `.groovy.meta` dan deskriptor `.tc`.

### 2.2 TypeScript & Node.js
- **Strict Type Soundness**: `strict: true` pada `tsconfig.json`. Dilarang menggunakan tipe `any` tanpa justifikasi arsitektur terdokumentasi.
- **Discriminated Unions**: Gunakan pola discriminated union untuk representasi state yang aman.
- **Pure Functions & Immutability**: Prioritaskan fungsi murni dan objek readonly untuk mencegah mutasi state tak terduga.

### 2.3 Python
- **Type Hinting**: Gunakan modul `typing` (`Optional`, `Union`, `List`, `Dict`) atau sintaks Python 3.10+ pipe union (`str | None`).
- **Data Validation**: Manfaatkan `Pydantic` atau `@dataclass(frozen=True)` untuk pemodelan DTO.

---

## 3. Disiplin Anti-Scope Creep & Anti-Stealth Edits

> [!IMPORTANT]
> **Strict Anti-Scope Creep, Simplicity & Orphan Hygiene Rule**:
> 1. **Pre-Existing Dead Code**: Jika melihat file atau baris kode lain yang menurutmu "kurang efisien" atau *dead code* warisan yang **TIDAK ada kaitannya dengan tugas aktif saat ini, DILARANG KERAS disentuh/diubah/dihapus**. Catat saja dan laporkan ke Yerly apakah perlu dibersihkan di task terpisah.
> 2. **Your Own Orphans**: Jika perubahan yang kamu buat sendiri meninggalkan import, variabel, atau helper yang menjadi tidak terpakai (*orphan*), kamu **WAJIB** membersihkan orphan buatanmu sendiri tersebut agar diff tetap bersih.
> 3. **Boundary-Safe Simplicity**: Pilih implementasi paling sederhana tanpa abstraksi spekulatif, namun jangan pernah menghapus error handling atau security/financial guard pada batas sistem (*I/O, network, DB, UI DOM*).

Setiap modifikasi file harus dilaporkan secara transparan dalam rangkuman pekerjaan (*No Stealth Edits*).

---

## 4. Alur Kerja Siklus Koding TDD (Test-Driven Development)

```mermaid
flowchart LR
    RED["1. RED: Tulis Test Case Gagal<br/>(Mendefinisikan Kebutuhan AC)"] --> GREEN["2. GREEN: Tulis Kode Minimal<br/>(Sampai Test Pass dengan Exit 0)"]
    GREEN --> REFACTOR["3. REFACTOR: Rapikan Kode<br/>(Tanpa Mengubah Kontrak & Behavioral Parity)"]
    REFACTOR --> VERIF["4. VERIFIKASI: Pastikan Seluruh Suite Hijau"]
```

---

## 5. Checklist Delivery /vibe-coding

```markdown
[ ] Kode terimplementasi secara bedah hanya pada berkas/fungsi target.
[ ] Invarian bahasa (AST depth == 0, zero fake API, strict types) terpenuhi 100%.
[ ] Error handling dan pertahanan null-safety defensif diterapkan.
[ ] Unit test atau skrip otomasi pendamping berhasil dieksekusi dengan status PASS.
[ ] Laporan perubahan diff disajikan secara terbuka ke Yerly tanpa modifikasi tersembunyi.
```

---
*Enterprise SDLC Engineering — Yerly*

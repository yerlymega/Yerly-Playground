---
name: vibe-refactor
description: >-
  Code craftsmanship, debt reduction, complexity elimination, and Big-O optimization mode.
  Use when Yerly asks to refactor existing files, eliminate code smells,
  decouple bloated modules, optimize performance, or modernize legacy code without altering public API contracts.
---

# /vibe-refactor — Code Craftsmanship & Complexity Elimination Mode

> **Mode:** Code Refactoring, Cyclomatic Complexity Elimination & Big-O Optimization  
> **Enterprise Standard:** Martin Fowler Refactoring Catalog / Clean Code Standards  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-refactor`

---

## 1. Visi & Filosofi Refaktorisasi Aman (Safe Refactoring)

Refaktorisasi yang merusak fungsi yang sudah berjalan (*breaking changes*) bukanlah refaktorisasi—itu adalah sabotase.

`/vibe-refactor` meningkatkan struktur internal kode, menurunkan kompleksitas siklomatis, dan mengeliminasi bau kode (*code smells*) **tanpa mengubah sedikit pun perilaku eksternal yang teramati (*Strict Behavioral Parity & Contract Invariant*)**.

```
┌─────────────────────────────────────────────────────────────┐
│                    REFACTORING AXIOM                        │
│  "Refactoring changes internal structure without changing   │
│   external observable behavior. Tests must pass before and  │
│   after every micro-step."                                  │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Taksonomi Bau Kode (Code Smells) & Pola Rekonstruksi

| Code Smell | Gejala Struktur | Pola Refaktorisasi Yerly |
| :--- | :--- | :--- |
| **Arrow Anti-Pattern** | Indentasi bersarang terlalu dalam (`if` dalam `for` dalam `if`) | Terapkan **Guard Clauses & Early Returns** untuk meratakan alur. |
| **God Class / Bloated Module**| Satu kelas memiliki ribuan baris dan puluhan tanggung jawab | Pisahkan ke dalam modul khusus sesuai Single Responsibility Principle (SRP). |
| **Long Parameter List** | Fungsi menerima lebih dari 4–5 argumen terpisah | Gabungkan ke dalam **Parameter Object / DTO**. |
| **Duplicated Logic (WET)** | Potongan kode serupa di-copy-paste di beberapa method | Ekstrak ke dalam fungsi helper murni (*Extract Method*). |
| **Magic Numbers / Literals** | Angka atau string literal tersebar di tengah algoritma | Ekstrak ke dalam konstanta bernama deskriptif (*Extract Constant*). |
| **Algoritma $O(n^2)$** | Nested loops untuk pencarian relasi data | Gunakan struktur data `Set` atau `Map` untuk menurunkan ke $O(n)$. |

---

## 3. Contoh Refaktorisasi Baku: Flattening Arrow Anti-Pattern

```groovy
// SEBELUM: Arrow Anti-Pattern bersarang dalam, sulit dibaca dan diuji
def processTransaction(Account account, Transaction tx) {
    if (account != null) {
        if (account.isActive()) {
            if (account.getBalance() >= tx.getAmount()) {
                account.deduct(tx.getAmount())
                return tx.execute()
            } else {
                throw new InsufficientBalanceException()
            }
        } else {
            throw new InactiveAccountException()
        }
    } else {
        throw new InvalidAccountException()
    }
}

// SESUDAH: Bersih, linear, dengan Guard Clauses & Early Returns
def processTransaction(Account account, Transaction tx) {
    if (account == null) throw new InvalidAccountException()
    if (!account.isActive()) throw new InactiveAccountException()
    if (account.getBalance() < tx.getAmount()) throw new InsufficientBalanceException()

    account.deduct(tx.getAmount())
    return tx.execute()
}
```

---

## 4. Protokol Keamanan Refaktorisasi Bertahap

```mermaid
flowchart TD
    PRE["1. Jalankan Seluruh Test Suite Baseline<br/>(Wajib 100% Pass Sebelum Refaktor Dimulai)"] --> STEP["2. Terapkan 1 Langkah Refaktorisasi Mikro<br/>(Misal: Ekstrak 1 Fungsi)"]
    STEP --> TEST["3. Jalankan Ulang Test Suite"]
    TEST --> CHK{"Apakah Masih 100% Pass?"}
    CHK -- Ya --> NEXT{"Masih Ada Code Smell?"}
    NEXT -- Ya --> STEP
    NEXT -- Tidak --> DONE["✅ Refaktorisasi Selesai Tanpa Regresi"]
    CHK -- Tidak --> ROLL["Rollback Langkah Terakhir & Analisis Masalah"]
```

---

## 5. Checklist Delivery /vibe-refactor

```markdown
[ ] Seluruh test suite baseline hijau sebelum baris pertama diubah.
[ ] Perilaku publik (public interface/methods) tidak mengalami perubahan kontrak.
[ ] Jika refactoring struktural meluas, alasan teknis, file terdampak, dan risiko telah dijelaskan.
[ ] Hanya artefak/import yatim (orphan) akibat perubahan sendiri yang dihapus; dead code warisan di luar cakupan dilaporkan terpisah.
[ ] Kompleksitas kode menurun (terbukti dari berkurangnya nesting dan panjang fungsi).
[ ] Tidak ada method fiktif atau kurawal Groovy tidak seimbang yang tercipta.
[ ] Seluruh test suite berhasil dieksekusi kembali dengan hasil 100% PASS.
```

---
*Enterprise SDLC Engineering — Yerly*

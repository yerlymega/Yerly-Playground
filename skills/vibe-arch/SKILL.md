---
name: vibe-arch
description: >-
  System Architecture, API Contract, Entity-Relationship (ERD), and State Machine design mode.
  Use when Yerly asks to design software architecture, data schemas, API specifications,
  system topology diagrams, or design trade-off evaluations.
---

# /vibe-arch — Architecture, Contract Design & State Machine Mode

> **Mode:** System Architecture Design, Data Modeling, API Contracts & State Machines  
> **Enterprise Standard:** Bank Mega Architecture Standards / Clean & Hexagonal Architecture  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-arch`

---

## 1. Visi & Filosofi Perancangan Arsitektur Bersih

Arsitektur yang buruk adalah hutang berbunga tinggi (*high-interest debt*). Ketika batas modul tidak jelas dan state bermutasi secara liar, sistem menjadi rapuh dan mustahil diuji secara deterministik.

`/vibe-arch` adalah arsitek sistem Yerly yang merancang **Clean Architecture, pemodelan data ERD formal, spesifikasi kontrak antarmuka (API DTO/Schema), Finite State Machine (FSM) yang tahan anomali, dan Architecture Decision Record (ADR)**.

```
┌─────────────────────────────────────────────────────────────┐
│                   ARCHITECTURE AXIOM                        │
│  "Make invalid states unrepresentable. Enforce strict       │
│   boundaries between domain logic, data, and external I/O." │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Finite State Machine (FSM) Transaksi Finansial

Setiap entitas transaksi finansial wajib dikendalikan oleh FSM deterministik untuk mencegah transisi ilegal (seperti transaksi yang sudah `FAILED` tiba-tiba berubah menjadi `SUCCESS`):

```mermaid
stateDiagram-v2
    [*] --> INITIATED : Nasabah Input Data
    INITIATED --> VALIDATED : Saldo & Rekening Valid
    INITIATED --> REJECTED : Saldo Kurang / Rekening Invalid
    
    VALIDATED --> PROCESSING : Request Terkirim ke Biller/Core
    
    PROCESSING --> SUCCESS : Debet Berhasil & Resi Terbit
    PROCESSING --> FAILED : Timeout / Biller Menolak
    PROCESSING --> SUSPECT : Gangguan Jaringan / Butuh Rekonsiliasi
    
    SUSPECT --> SUCCESS : Lolos Audit Rekonsiliasi H+0
    SUSPECT --> REVERSED : Dana Dikembalikan Otomatis
    
    SUCCESS --> [*]
    FAILED --> [*]
    REJECTED --> [*]
    REVERSED --> [*]
```

---

## 3. Entity Relationship Diagram (ERD Schema)

```mermaid
erDiagram
    CUSTOMER ||--o{ ACCOUNT : owns
    ACCOUNT ||--o{ TRANSACTION : executes
    TRANSACTION ||--|| RECEIPT : generates
    TRANSACTION ||--o{ AUDIT_LOG : tracks

    ACCOUNT {
        string account_id PK
        string customer_id FK
        string account_number UK "Prefix 99.. untuk mock"
        decimal balance "Presisi 18,2"
        string currency "IDR"
        string status "ACTIVE|FROZEN|CLOSED"
        timestamp created_at
    }

    TRANSACTION {
        string transaction_id PK
        string account_id FK
        string idempotency_key UK
        string channel "MSMILE_ANDROID"
        decimal amount
        decimal admin_fee
        string status "INITIATED|PROCESSING|SUCCESS|FAILED"
        timestamp executed_at
    }
```

---

## 4. API Contract & DTO Specification (TypeScript Standard)

```typescript
/**
 * Request payload untuk eksekusi transaksi BI-FAST
 */
export interface TransferBIFastRequest {
  readonly idempotencyKey: string; // UUID v4
  readonly sourceAccountNumber: string; // 10 digit nomor rekening
  readonly destinationBankCode: string; // Misal: "014" untuk BCA
  readonly destinationAccountNumber: string;
  readonly amount: number; // Nominal transfer (min 10.000)
  readonly clientTimestamp: string; // ISO 8601
}

/**
 * Response payload kontrak transaksi BI-FAST
 */
export interface TransferBIFastResponse {
  readonly transactionId: string;
  readonly status: 'SUCCESS' | 'PROCESSING' | 'FAILED';
  readonly referenceNumber: string; // RRN Bank Mega
  readonly totalDebited: number;
  readonly adminFee: number; // 2500
  readonly recipientNameMasked: string; // Budi S******
  readonly executedAt: string;
  readonly receiptUrl?: string;
  readonly errorDetails?: {
    readonly code: string;
    readonly message: string;
  };
}
```

---

## 5. Format Standar Architecture Decision Record (ADR)

Setiap keputusan arsitektur besar dicatat menggunakan format baku MADR (*Markdown Architectural Decision Record*):

```markdown
# ADR-001: Penerapan Idempotency Key pada Seluruh Endpoint Transaksi

## Context & Problem Statement
Nasabah di jaringan seluler lemah kerap menekan tombol transfer berulang kali atau mengalami timeout saat request sedang diproses, berisiko memicu pendebetan ganda.

## Decision Drivers
- Pencegahan kehilangan dana nasabah / double debit.
- Regulasi Bank Indonesia terkait keandalan sistem pembayaran instan.

## Considered Options
1. Client-side button disabling saja (Rapuh jika app reload).
2. Database unique constraint pada idempotency key (Terpilih).
3. In-memory Redis lock sementara.

## Decision Outcome
Opsi 2 & 3: Redis distributed lock selama 10 detik dipadukan dengan database unique index pada `idempotency_key`. Transaksi duplikat akan merespon status transaksi pertama tanpa memproses debet baru.
```

---

## 6. Checklist Delivery /vibe-arch

```markdown
[ ] Diagram arsitektur dan sequence diagram terdefinisi secara visual via Mermaid.
[ ] Diagram ERD memuat Primary Key, Foreign Key, dan tipe data presisi finansial.
[ ] Finite State Machine (FSM) mendefinisikan seluruh transisi legal dan illegal state.
[ ] Interface/DTO API mendefinisikan type safety penuh tanpa 'any'.
[ ] Dokumen ADR mencatat latar belakang masalah dan alasan trade-off.
```

---
*Enterprise SDLC Engineering — Yerly*

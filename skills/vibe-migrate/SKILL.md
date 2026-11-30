---
name: vibe-migrate
description: >-
  Master Polyglot Code Migration, Idiomatic Transpilation & Modularization Engine.
  Use when Yerly asks to migrate, port, or rewrite codebases between programming languages
  (Node.js/TS, Python, Go, Java, Kotlin, Rust, C#) with built-in DRY, Clean Architecture,
  library equivalence mapping, runtime semantics traps, golden parity, and SemVer governance.
---

# /vibe-migrate — Master Polyglot Code Migration & Modularization Engine 🌸🚀

> **Status**: Core Implementation & Architecture Mode  
> **Partner**: Yerly & Yerly  
> **Aliases**: `/vibe-migrate`, `/migrate`, `/vibe migrate`, `/ship migrate`, `/ship migrate plan`  
> **Standard**: Clean Architecture • Zero Regression • 100% Idiomatic Target Code • 19-Point Delivery Gate  

`/vibe-migrate` adalah mesin migrasi bahasa pemrograman cerdas yang dirancang bukan sekadar untuk menerjemahkan sintaks baris demi baris, melainkan **merestrukturisasi dan memodernisasi kode secara idiomatik** ke dalam bahasa target. Setiap hasil migrasi otomatis menerapkan **Stage 0 Deep Analysis, Runtime Semantics Trap Guard, Golden Parity Contract Lock, Phased Strangler-Fig Cutover, 19-Point Code Quality Gate, dan SemVer Sign-Off**.

---

## 🧭 Dual Invocation & Shorthand Aliases

Yerly dapat memicu modul ini melalui beberapa cara:
1. **Direct Slash Command**: `/vibe-migrate`
2. **Shorthand Alias**: `/migrate`
3. **Master Gateway**: `/vibe migrate`
4. **1-Command Orchestrator Bridge**: `/ship migrate <target> <A -> B>` (eksekusi penuh) atau `/ship migrate plan <target> <A -> B>` (*read-only* plan sebelum ngoding)
5. **Incremental `* -> Rust` Differential Porting**: Untuk porting bertahap ke Rust (*single-unit FFI/batch* atau *whole-app front-door lift*), gunakan [`/rust-port`](../rust-port/SKILL.md) dan [`RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md`](../../playbooks/parts/03-software-engineering/RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md).
5. **Incremental `* -> Rust` Differential Porting**: Untuk porting bertahap ke Rust (*single-unit FFI/batch* atau *whole-app front-door lift*), gunakan [`/rust-port`](../rust-port/SKILL.md) dan [`RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md`](../../playbooks/parts/03-software-engineering/RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md).
5. **Incremental `* -> Rust` Differential Porting**: Untuk porting bertahap ke Rust (*single-unit FFI/batch* atau *whole-app front-door lift*), gunakan [`/rust-port`](../rust-port/SKILL.md) dan [`RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md`](../../playbooks/parts/03-software-engineering/RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md).

---

## 🎯 5-Stage Migration Protocol

```text
┌────────────────────────────────────────────────┐       ┌────────────────────────────────────────────────┐
│ Stage 1: Source Recon & Runtime Semantics Trap │ ────> │ Stage 2: Interactive Stack & Phased Plan (PCS) │
└────────────────────────────────────────────────┘       └────────────────────────────────────────────────┘
                                                                                  │
                                                                                  ▼
┌────────────────────────────────────────────────┐       ┌────────────────────────────────────────────────┐
│ Stage 4: Strangler-Fig Idiomatic Build (<300L) │ <──── │ Stage 3: Equivalence Mapping & Golden Lock     │
└────────────────────────────────────────────────┘       └────────────────────────────────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────────┐
│ Stage 5: Golden Parity, 19-Point Audit & SemVer│
└────────────────────────────────────────────────┘
```

### 1. Stage 1: Source AST, Dependency & Runtime Semantics Reconnaissance (`Read-Before-Plan`)
- Memindai bahasa asal, versi runtime, build tool/package manifest (`package.json`, `requirements.txt`, `go.mod`, `pom.xml`, `build.gradle`, dll.) serta seluruh *callers* & *blast radius*.
- Memetakan arsitektur existing: file monolithic/god-classes, coupling antar modul, format input/output data, dan error handling conventions.
- **Runtime Semantics Trap Check**: Audit jebakan perilaku lintas bahasa sebelum menulis kode target:
  - *Numeric Precision*: `JS Number` / IEEE-754 float vs `Python Decimal` vs integer/fixed-point Go/Rust.
  - *Concurrency & Memory*: Node event loop vs Python GIL/`asyncio` vs Go goroutines/channels vs Rust ownership/borrow checker.
  - *Nullability, UTF-8 & Cross-Platform Paths*: `undefined`/`null`/`None`, UTF-8 tanpa C1 control chars, `path.join`/`pathlib.Path`.
  - *Error Semantics*: `throw`/exceptions vs `Result<T, E>` / explicit `if err != nil`.

### 2. Stage 2: Interactive Target Stack, Phase Roadmap & Implementation Plan
- Jika target bahasa/framework belum ditentukan secara spesifik oleh Yerly, gunakan `ask_question` untuk menyajikan opsi arsitektur terbaik (Framework, Tooling/Package Manager, Concurrency Model, Clean/Hexagonal Architecture).
- Susun **Phase Roadmap** (total phase pasti + garis finis), **Implementation Plan** (file target, kontrak API/data, dependensi lintas OS, SemVer & strategi rollback), dan **Actionable Task List** terurut (*Core Domain & Golden Fixtures → I/O Adapters → API/CLI/UI → Parity Cutover*).
- Jika dipanggil dengan `/ship migrate plan`, **STOP setelah tahap ini** dan tunggu persetujuan Yerly tanpa mengubah file apa pun.

### 3. Stage 3: Library Equivalence Mapping & Golden Parity Contract Lock
- Memetakan seluruh library/package di bahasa asal ke pustaka standar industri paling matang dan idiomatik di bahasa tujuan (hindari library usang/deprecated, prioritaskan strong typing).
- **Golden Parity & Fixture Contract Lock**: Tangkap terlebih dahulu kontrak & *golden input/output* bahasa asal (JSON request/response schema, HTTP status code, CLI flags, exit code, format file/cache, dan pesan error batas) sebelum menulis kode bahasa target.

### 4. Stage 4: Phased Strangler-Fig Idiomatic Transpilation (<300L/module)
- Menulis ulang kode secara bertahap (Strangler-Fig) sesuai konvensi idiomatik bahasa target:
  - **Python**: PEP 8, Type Hints, Pydantic v2 / Dataclasses, Context Managers (`with`), Generator, List Comprehensions, Asyncio.
  - **Go**: Idiomatic error handling (`if err != nil`), Implicit Interfaces, Goroutines & Channels, Struct Tags, Pointer vs Value receivers.
  - **TypeScript/Node.js**: Strict TypeScript, Zod validation, Async/await, Functional programming patterns.
  - **Rust**: Ownership & Borrow checker safety, Result/Option enums, Pattern Matching, Zero-cost abstractions.
- **Pemisahan Layer Modular (Clean Architecture, `<300` baris/modul)**:
  - `domain/models/`: Definisi entitas data dan skema validasi.
  - `services/usecases/`: Logika bisnis murni (bebas dari dependency framework).
  - `repositories/adapters/`: Akses database, disk, atau external API.
  - `api/handlers/` atau `controllers/`: Thin HTTP/CLI controller.
  - `core/config/`: Konfigurasi environment tersentralisasi.
- **19-Point Code Quality Gate**: Wajib penuhi seluruh kriteria `~/.gemini/config/rules/03_code_quality_semver_delivery_gate.md` (DRY, SRP, Guard Clauses, Zero magic hardcode, Security hygiene, Cross-platform portability).

### 5. Stage 5: Side-by-Side Parity Verification & SemVer Sign-Off
- Verifikasi *side-by-side* menggunakan Golden Fixtures dari Stage 3 (JSON payload, HTTP status codes `200/201/400/401/404/422/500`, CLI flags/exit codes, serta boundary/security negative tests).
- Menghasilkan unit & integration test di bahasa tujuan (`pytest`, Go `testing`, `vitest`, `cargo test`) hingga `exit code 0`.
- **SemVer & Migration Guide Sign-Off**:
  - `PATCH` / `MINOR` jika migrasi hanya internal module/library dan kontrak eksternal tetap 100% kompatibel.
  - `MAJOR` (`X.0.0`) jika migrasi mengubah runtime, toolchain, CLI/API contract, atau cara deployment — wajib sertakan `MIGRATION.md` dan langkah *rollback*.

---

## 📚 Built-in Library Equivalence Matrices

### 🟢 Node.js / TypeScript ➔ Python
| Ekosistem Node.js / TypeScript | Pustaka Ekivalen Python (Target) | Catatan & Best Practice |
|---|---|---|
| `express` / `fastify` | `fastapi` | Modern ASGI, auto OpenAPI docs, Pydantic validation |
| `express` (minimalist) | `flask` / `litestar` | Untuk skrip ringan atau microservice sederhana |
| `axios` / `node-fetch` / `got` | `httpx` (async) / `requests` | `httpx` mendukung HTTP/2 dan fully async |
| `prisma` / `typeorm` / `sequelize`| `sqlalchemy` (v2 async) + `alembic` | Standar industri Python untuk enterprise data |
| `mongoose` (MongoDB) | `motor` + `beanie` / `pymongo` | ODM async modern untuk MongoDB |
| `zod` / `joi` / `yup` | `pydantic` (v2) | Validasi schema berkinerja tinggi (Rust core) |
| `jsonwebtoken` | `pyjwt` / `python-jose` | Standar encode/decode JWT |
| `bcrypt` | `bcrypt` / `passlib[bcrypt]` | Secure password hashing |
| `dotenv` | `pydantic-settings` / `python-dotenv` | Type-safe settings management |
| `jest` / `vitest` / `mocha` | `pytest` + `pytest-asyncio` | Ekosistem testing paling kaya di Python |
| `winston` / `pino` | `loguru` / `logging` (structlog) | Logging terstruktur dengan context tracing |
| `lodash` / `ramda` | Pustaka standar (`itertools`, `functools`) | Lebih disukai idioms native Python |

### 🔵 Python ➔ Go (Golang)
| Ekosistem Python | Pustaka Ekivalen Go (Target) | Catatan & Best Practice |
|---|---|---|
| `fastapi` / `flask` | `gin-gonic/gin` / `go-chi/chi` / `fiber` | `chi` untuk idiomatic stdlib net/http; `fiber` untuk performa |
| `pydantic` | Go Structs + `go-playground/validator` | Validasi menggunakan struct tags |
| `requests` / `httpx` | Native `net/http` + `context.Context` | Selalu oper `context.Context` untuk timeout |
| `sqlalchemy` | `gorm.io/gorm` / `ent` / `sqlx` | `sqlx` untuk kontrol SQL presisi; `gorm` untuk rapid ORM |
| `celery` | `hibiken/asynq` / `RichardKnop/machinery` | Background task worker berbasis Redis |
| `pytest` | Native `testing` + `testify/assert` | Idiomatic table-driven tests |
| `loguru` | `uber-go/zap` / `rs/zerolog` / stdlib `slog` | Zero-allocation structured logging |

### 🟡 Groovy (Katalon Studio) ➔ Python (Appium / Playwright)
| Katalon / Groovy | Pustaka Ekivalen Python | Catatan & Best Practice |
|---|---|---|
| `Mobile.tap(...)` | `driver.find_element(...).click()` | Menggunakan Appium Python Client (v2.x) |
| `findTestObject('...')` | `AppiumBy.XPATH`, `AppiumBy.ACCESSIBILITY_ID` | Pemisahan locator ke Page Object Model (POM) |
| `WebUI.setText(...)` | `page.fill(...)` (Playwright) | Async/await Playwright Python |
| Test Suites (`.ts`, `.tsc`) | `pytest` markers & test classes | Mengelompokkan uji via `@pytest.mark.regression` |

---

## 🏛️ Built-in Architecture & Modularization Blueprint

Setiap kode yang dimigrasikan otomatis distrukturkan mengikuti arsitektur bersih:

```text
target-project/
├── core/
│   ├── config.py         # Konfigurasi aplikasi & environment type-safe
│   └── exceptions.py     # Custom domain exceptions
├── domain/
│   ├── models.py         # Skema data murni (Pydantic / Structs)
│   └── interfaces.py     # Contract / Interfaces untuk decoupling
├── services/
│   └── <feature>_service.py # Logika bisnis murni (DRY, Zero Framework Coupling)
├── repositories/
│   └── <feature>_repo.py    # Abstraksi database / external service
├── api/
│   ├── dependencies.py   # Dependency injection providers
│   └── routes/           # Endpoint controllers / handlers tipis
└── tests/
    ├── conftest.py       # Fixtures & golden parity dependencies
    └── test_<feature>.py # Behavioral parity test suite
```

---

## 🛡️ Supreme Invariants & Aturan Keamanan Migrasi

1. **Zero Silent Contract Change**: Dilarang mengubah nama field JSON, CLI flag, exit code, atau status response HTTP tanpa izin tertulis Yerly.
2. **Non-Destructive Cutover**: Kode sumber bahasa asal WAJIB dipertahankan utuh hingga implementasi bahasa target lolos 100% golden parity test.
3. **Strict Anti-Spaghetti & 19-Point Gate**: Jangan pernah menjiplak gaya bahasa asal ke bahasa target. Gunakan idioms resmi bahasa tujuan serta penuhi batas `<300` baris/modul, DRY, strict types, dan security hygiene.
4. **Interactive Confirmation**: Selalu konfirmasikan stack pilihan, Phase Roadmap, dan rancangan struktur direktori kepada Yerly sebelum menulis kode skala penuh.

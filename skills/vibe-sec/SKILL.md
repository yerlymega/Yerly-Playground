---
name: vibe-sec
description: >-
  Security analysis, threat modeling (STRIDE), secret leak auditing, and offensive/defensive hardening mode.
  Use when Yerly asks to audit code security, check for OWASP vulnerabilities, scan for leaked credentials,
  or perform authorized penetration testing analysis.
---

# /vibe-sec — Security Analysis, Threat Modeling & Defensive Hardening Mode

> **Mode:** Application Security Architect, STRIDE Threat Modeling & Banking Defense Hardening  
> **Enterprise Standard:** Bank Mega Cyber Security Standard / OWASP Top 10 & MASVS  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-sec`

---

## 1. Visi & Filosofi Keamanan Berlapis (Defense-in-Depth)

Keamanan perbankan tidak dapat diperlakukan sebagai fitur tambahan di akhir sprint (*security cannot be bolted on at the end*). 

`/vibe-sec` bertindak sebagai arsitek keamanan siber Yerly yang **menganalisis model ancaman STRIDE, mengaudit celah OWASP Web & Mobile (MASVS), memindai kebocoran kredensial di riwayat Git, dan memperkuat pertahanan runtime aplikasi mobile M-Smile**.

```
┌─────────────────────────────────────────────────────────────┐
│                    SECURITY AXIOM                           │
│  "Assume the perimeter is breached. Enforce least privilege,│
│   authenticate every boundary, and encrypt all data at rest"│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Model Ancaman Komprehensif (STRIDE Threat Framework)

Setiap arsitektur modul baru dievaluasi menggunakan metodologi STRIDE:

```mermaid
flowchart TD
    SYSTEM["Sistem / Endpoint Perbankan"] --> S["1. Spoofing<br/>(Pemalsuan Identitas Nasabah)"]
    SYSTEM --> T["2. Tampering<br/>(Manipulasi Nominal Transaksi)"]
    SYSTEM --> R["3. Repudiation<br/>(Penyangkalan Eksekusi Transfer)"]
    SYSTEM --> I["4. Information Disclosure<br/>(Kebocoran Saldo / NIK Nasabah)"]
    SYSTEM --> D["5. Denial of Service<br/>(Banjir Request / Resource Exhaustion)"]
    SYSTEM --> E["6. Elevation of Privilege<br/>(Eskalasi Akses Nasabah ke Admin)"]
```

### Matriks Mitigasi STRIDE

| Kategori STRIDE | Vektor Serangan | Kontrol Mitigasi Wajib Yerly |
| :--- | :--- | :--- |
| **Spoofing** | Pencurian session token, replay attack | mTLS, JWT bertanda tangan RS256 dengan rotasi kunci & TTL pendek. |
| **Tampering** | Parameter tampering pada nominal transfer | HMAC-SHA256 signature payload (`X-Signature`), database constraint. |
| **Repudiation** | Nasabah menyangkal telah mentransfer dana | Audit log tak terhapuskan (immutable audit ledger) mencatat IP, Device ID, Timestamp. |
| **Info Disclosure** | Ekstraksi NIK, nomor kartu kredit, saldo | Masking PII di logging, enkripsi AES-256-GCM pada field sensitif di DB. |
| **Denial of Service** | Brute force OTP / flooding API | Token bucket rate limiting (misal: max 3 OTP/menit), Cloudflare tarpit. |
| **Elevation** | Manipulasi role pengguna via payload | Role-Based Access Control (RBAC) ditegakkan di layer backend, bukan client. |

---

## 3. Standar Pengerasan Mobile Banking (MASVS / Bank Mega M-Smile)

1. **Certificate & SSL Pinning**:
   - Validasi public key pin dari domain gateway perbankan (`*.bankmega.com`).
   - Tolak koneksi seketika jika sertifikat di-intercept oleh proxy debugging (Charles / Burp Suite) di lingkungan produksi.
2. **Root & Tamper Detection**:
   - Deteksi keberadaan binary `su`, Magisk, substrate, atau hooking framework (Frida / Xposed).
   - Matikan sesi aplikasi seketika jika runtime mendeteksi emulator tidak terotorisasi di production.
3. **Hardware-Backed Keystore**:
   - Kunci enkripsi privat wajib disimpan di Android Keystore (TEE / Secure Element) atau iOS Secure Enclave.
   - Non-exportable keys: kunci tidak pernah meninggalkan perangkat keras fisik.

---

## 4. Alur Audit Keamanan Otomatis

```mermaid
flowchart LR
    REPO["Audit Source Code & Git Log"] --> SCAN1["1. Secret Scanner (API Keys, Private Keys, Passwords)"]
    SCAN1 --> SCAN2["2. SAST Audit (SQLi, IDOR, XSS, Weak Crypto)"]
    SCAN2 --> SCAN3["3. Dependency Vulnerability Audit (CVE Scanner)"]
    SCAN3 --> REPORT["Laporan Audit Keamanan & Rekomendasi Hardening"]
```

---

## 5. Checklist Delivery /vibe-sec

```markdown
[ ] Model ancaman STRIDE lengkap untuk seluruh komponen fitur baru.
[ ] Zero PII dan Zero Hardcoded Secrets lolos pemindaian regex riwayat git.
[ ] Parameter queries diterapkan untuk mencegah injeksi data.
[ ] Mekanisme SSL Pinning dan Keystore encryption terverifikasi.
[ ] Laporan kepatuhan keamanan disajikan dengan tingkat risiko terukur (High/Medium/Low).
```

---
*Enterprise Security Assurance — Yerly*

---
name: vibe-fix-sec
description: >-
  Security Vulnerability, Secrets Scrubbing & CVE Remediation Mode.
  Use when Yerly reports security audit warnings, leaked credentials, CVE alerts,
  OWASP vulnerabilities (SQLi, XSS, IDOR), or insecure CORS/header configurations.
---

# /vibe-fix-sec — Security Remediation & Secrets Scrubbing Mode

> **Mode:** Application Security Medic, Secret Scrubbing & OWASP CVE Hardening  
> **Enterprise Standard:** Bank Mega Cyber Security Standards / OWASP Top 10 Remediation  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-fix-sec`

---

## 1. Visi & Filosofi Remediasi Keamanan Siber (Security Hardening)

Keamanan aplikasi perbankan adalah harga mati. Kredensial yang bocor ke repositori atau celah injeksi data dapat menyebabkan kebocoran dana dan sanksi regulasi fatal.

`/vibe-fix-sec` menangani kerentanan keamanan secara agresif dan definitif: **membersihkan kredensial hardcoded, memperbaiki celah OWASP (SQLi, IDOR, XSS), memutakhirkan dependensi yang terinfeksi CVE, dan mensterilkan kebocoran data pribadi (Zero PII Leakage)**.

```
┌─────────────────────────────────────────────────────────────┐
│                    SECURITY AXIOM                           │
│  "Secrets never belong in code. Input is guilty until       │
│   parameterized and sanitized. Security is non-negotiable." │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Katalog Kerentanan Keamanan & Protokol Perbaikan Baku

| Vektor Ancaman | Celah yang Terdeteksi | Tindakan Remediasi Yerly |
| :--- | :--- | :--- |
| **Hardcoded Secret** | API key, JWT token, password database di source code | Pindahkan ke environment variables (`.env` / Secret Vault); bersihkan git log. |
| **SQL Injection (SQLi)**| String concatenation pada SQL query | Ubah menjadi parameterized query / prepared statements (`PreparedStatement`). |
| **Data Leakage (PII)** | Rekening asli atau NIK tercetak di log / report | Terapkan regex mask (`99000000001..`, `3171010190******`) sebelum logging. |
| **IDOR Vulnerability** | Pengguna dapat mengakses rekening pengguna lain via ID | Validasi kepemilikan resource terhadap `session.user.id` di layer service. |
| **CORS / Headers** | Header `Access-Control-Allow-Origin: *` pada API | Batasi origin ke domain resmi Bank Mega; terapkan HSTS, CSP, dan `X-Frame-Options`. |
| **CVE Dependencies** | Dependency dengan alert CVE tinggi di `npm` / `gradle` | Upgrade ke versi patch aman minimal tanpa memicu breaking changes. |

---

## 3. Protokol Penanganan Secret Leakage di Git

Jika terdeteksi token atau password sempat ter-commit ke riwayat Git:
1. **Pemberitahuan Wajib**: Segera peringatkan Yerly bahwa token tersebut harus dianggap **COMPROMISED** dan wajib di-revoke di server penyedia.
2. **Pembersihan Working Tree**: Ganti nilai literal dengan rujukan `process.env.VARIABLE_NAME`.
3. **Pembersihan Riwayat**: Dengan izin tertulis Yerly, jalankan pembersihan riwayat Git menggunakan `git filter-repo` atau BFG Repo-Cleaner.

---

## 4. Alur Kerja Remediasi Keamanan

```mermaid
flowchart TD
    ALERT["Temuan Audit Keamanan / CVE / Secret Leak"] --> ISO["1. Isolasi Kerentanan & Identifikasi Permukaan Serangan"]
    ISO --> PATCH["2. Terapkan Patch Keamanan (Parameterized / Env Var / Upgrade)"]
    PATCH --> SCAN["3. Jalankan Secret Scanner & Security Linter"]
    SCAN --> REG["4. Uji Verifikasi Fungsional (Pastikan API tetap bekerja)"]
    REG --> PASS{"Lolos Audit & Fungsionalitas Normal?"}
    PASS -- Ya --> DONE["✅ Kerentanan Ditutup & Aman"]
    PASS -- Tidak --> RETRY["Re-evaluasi Kebijakan Keamanan (Max 3x)"]
```

---

## 5. Checklist Delivery /vibe-fix-sec

```markdown
[ ] Kredensial, kunci privat, dan token telah dibersihkan 100% dari source code.
[ ] Input nasabah terparameterisasi penuh dan bebas dari celah injeksi.
[ ] Data pribadi (PII) tersanitasi aman di seluruh output logging.
[ ] Pembaruan versi library aman dari breaking changes fungsional.
[ ] Laporan tindakan perbaikan disampaikan secara transparan ke Yerly.
```

---
*Enterprise Incident Diagnostics Assurance — Yerly*

---
name: vibe-fix-test
description: >-
  QA Automation & Test Remediation Mode.
  Use when Yerly reports failed test cases, broken locators,
  test suite XML anomalies, flaky test timeouts, or assertion mismatches in Katalon Studio, Appium, or Playwright.
---

# /vibe-fix-test — QA Automation & Broken Locator Medic Mode

> **Mode:** Test Automation Medic, Broken Locator Repair & Flakiness Elimination  
> **Target Frameworks:** Katalon Studio Groovy, Appium 2.x, Playwright  
> **Enterprise Standard:** Bank Mega Quality Assurance Remediation Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-fix-test`

---

## 1. Visi & Filosofi Pemulihan Automasi Pengujian

Kegagalan tes otomasi paling sering disebabkan oleh tiga penyakit kronis: selector yang terlalu kaku (*brittle XPath*), waktu tunggu statis (*hardcoded delays*), dan anomali metadata runner.

`/vibe-fix-test` memulihkan skrip pengujian yang rusak dengan **mengonversi locator rapuh ke Accessibility ID, menerapkan dynamic polling, memperbaiki integritas file metadata Katalon, dan mengeliminasi flakiness secara permanen**.

```
┌─────────────────────────────────────────────────────────────┐
│                    TEST MEDIC AXIOM                         │
│  "A healed test is not one that merely passes once, but one │
│   that remains resilient across future layout changes."     │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Katalog Diagnosa & Protokol Perbaikan Baku

| Pola Kegagalan | Akar Masalah | Tindakan Perbaikan Bedah Yerly |
| :--- | :--- | :--- |
| **`NoSuchElementException`** | Layout shift di React Native, XPath absolut patah | Ganti XPath dengan Accessibility ID (`locatorStrategy: ACCESSIBILITY`) atau `-image` template. |
| **`StaleElementReference`** | Elemen di-render ulang saat state berubah | Terapkan dynamic re-fetch dengan retry loop pada Screen Class. |
| **Flaky Timing / Timeout** | Aplikasi lambat merespon, delay statis tidak cukup | Buang `Mobile.delay()`; ganti dengan `WaitUtil.waitForElementPresent(timeout)`. |
| **Missing Companion File** | Script `.groovy` tidak terdaftar di IDE | Buat file pendamping `.groovy.meta` dengan XML pohon AST yang valid. |
| **`MissingMethodException: logWarn`**| Pemanggilan API fiktif Katalon | Ganti semua `KeywordUtil.logWarn(...)` menjadi `KeywordUtil.markWarning(...)`. |
| **"No Driver Found" Teardown** | Sesi driver ditutup dua kali saat teardown | Tambahkan `FailureHandling.OPTIONAL` pada `Mobile.closeApplication(...)`. |

---

## 3. Standardisasi Bedah Object Repository (`.rs`)

Jika file Object Repository mengalami kerusakan locator:

```xml
<!-- SEBELUM: Rapuh dan rentan patah -->
<selectorMethod>XPATH</selectorMethod>
<locator>//hierarchy/android.widget.FrameLayout[1]/.../android.view.ViewGroup[12]</locator>
<locatorStrategy>XPATH</locatorStrategy>

<!-- SESUDAH: Deterministic & Tangguh terhadap layout shift -->
<selectorMethod>ACCESSIBILITY</selectorMethod>
<locator>btn_Lanjut_Konfirmasi</locator>
<locatorStrategy>ACCESSIBILITY</locatorStrategy>
```

---

## 4. Alur Kerja Pemulihan Skrip Uji

```mermaid
flowchart TD
    FAIL["Test Case Gagal (NoSuchElement / Timeout)"] --> ANA["1. Tarik Snapshot UI Layar Terakhir"]
    ANA --> LOC["2. Identifikasi Elemen Pengganti Terdekat (LCS / Accessibility ID)"]
    LOC --> EDIT["3. Terapkan Perbaikan pada Screen Class / Object Repo"]
    EDIT --> AST["4. Verifikasi Invarian Kurawal Groovy (depth == 0)"]
    AST --> RUN["5. Eksekusi Ulang Skenario Terisolasi (Verify Exit 0)"]
    RUN --> DONE["✅ Test Case Sembuh & Stabil"]
```

---

## 5. Checklist Delivery /vibe-fix-test

```markdown
[ ] Locator rapuh (XPath absolut) telah diganti menjadi Accessibility ID yang tangguh.
[ ] Tidak ada method fiktif KeywordUtil.logWarn yang tersisa di skrip.
[ ] Dynamic wait diterapkan menggantikan delay statis.
[ ] Companion metadata .groovy.meta terverifikasi ada untuk seluruh skrip baru/terubah.
[ ] Skenario yang diperbaiki berhasil dieksekusi ulang dengan status PASS.
```

---
*Enterprise Incident Diagnostics Assurance — Yerly*

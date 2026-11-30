---
name: vibe-obf-cs
description: >-
  Specialized C# / .NET Assembly Protection & CIL Obfuscation Mode.
  Use when Yerly asks to protect, scramble, encrypt strings, or armor .NET assemblies (DLL/EXE) against ILSpy, dnSpy, and de4dot.
---

# /vibe-obf-cs — C# / .NET Assembly Armor & CIL Protection Mode

> **Mode:** CIL Bytecode Scrambling, Control-Flow Confusion & Anti-ILSpy Assembly Armor  
> **Target Frameworks:** .NET 8 / 9, .NET Framework 4.8, Mono, Unity (IL2CPP)  
> **Enterprise Standard:** Zero Behavioral Drift & Anti-Decompilation Metadata Armor  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-obf-cs`

---

## 1. Visi & Filosofi Pengerasan .NET Assembly

Assembly .NET (`.dll` / `.exe`) mengompilasi kode C# menjadi Common Intermediate Language (CIL) yang sarat dengan metadata lengkap, sehingga sangat mudah didekompilasi kembali menjadi source code C# asli mendekati 100% menggunakan ILSpy atau dnSpy.

`/vibe-obf-cs` mengamankan assembly C# dengan **mengacak simbol CIL, mengaburkan kontrol alur percabangan (*Control Flow Confusion*), mengenkripsi literal string, merusak analisis decompilation tree, dan memasang verifikasi integritas runtime**.

```
┌─────────────────────────────────────────────────────────────┐
│                    .NET ARMOR AXIOM                         │
│  "Render CIL instructions opaque to AST reconstructors;     │
│   break decompiler control-flow analysis with dead branches"│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Vektor Pengerasan Assembly .NET

```mermaid
flowchart TD
    DLL["Assembly C# Asli (.dll / .exe)"] --> T1["1. CIL Symbol Renaming<br/>(Scramble nama ke karakter Unicode / Md5)"]
    T1 --> T2["2. Control Flow Confusion<br/>(Sisipkan branch tak bersyarat & dead blocks)"]
    T2 --> T3["3. String & Resource Encryption<br/>(Enkripsi string literal dengan dynamic decryptor)"]
    T3 --> T4["4. Anti-Tamper & Anti-Dump<br/>(Validasi Strong Name & PE Header Memory Lock)"]
    T4 --> T5["5. Metadata Corruption Attributes<br/>([SuppressIldasm] & Anti-ILSpy markers)"]
    T5 --> OUT["Armored Protected .NET Assembly"]
```

---

## 3. Konfigurasi Proteksi Baku (Obfuscar / ConfuserEx Standard)

```xml
<Obfuscator>
  <Var name="InPath" value="./bin/Release/net8.0" />
  <Var name="OutPath" value="./bin/Protected" />
  <Var name="KeepPublicApi" value="true" />
  <Var name="HidePrivateApi" value="true" />
  <Var name="RenameProperties" value="true" />
  <Var name="RenameEvents" value="true" />
  <Var name="RenameFields" value="true" />
  <Var name="UseUnicodeNames" value="true" />
  <Var name="HideStrings" value="true" />
  <Var name="OptimizeMethods" value="true" />
  <Module assemblyFile="BankMega.Core.Services.dll" />
</Obfuscator>
```

---

## 4. Preservasi Refleksi & Serialisasi JSON

- **Data Transfer Objects (DTOs)**: Properti publik yang digunakan untuk serialisasi JSON (misal `System.Text.Json` atau `Newtonsoft.Json`) harus dikecualikan dari pengacakan nama atau didekorasi dengan atribut `[JsonPropertyName("...")]`.
- **Dependency Injection (DI)**: Interface dan kelas implementasi yang didaftarkan ke container `IServiceCollection` harus mempertahankan relasi tipe data yang valid.

---

## 5. Checklist Delivery /vibe-obf-cs

```markdown
[ ] Assembly C# terproteksi dan gagal dibaca secara jelas oleh ILSpy / dnSpy.
[ ] String sensitif (kunci API, endpoint, connection string) tersandi di metadata.
[ ] Properti serialisasi JSON tetap dapat di-serialize/deserialize tanpa crash.
[ ] Behavioral parity terverifikasi melalui eksekusi unit test runner (dotnet test).
```

---
*Enterprise Code Hardening Assurance — Yerly*

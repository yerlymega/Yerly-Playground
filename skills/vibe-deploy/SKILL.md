---
name: vibe-deploy
description: >-
  DevOps delivery, CI/CD pipeline configuration, Docker containerization, and release runbook mode.
  Use when Yerly asks to prepare releases, write deployment scripts,
  create GitHub Actions workflows, configure Dockerfiles, or design rollback plans for production.
---

# /vibe-deploy — DevOps Delivery, CI/CD & Production Release Runbook Mode

> **Mode:** DevOps Engineer, CI/CD Pipeline Architect & Zero-Downtime Release Runbook  
> **Target Toolchains:** GitHub Actions, Docker, Kubernetes, Cloud Deployments  
> **Enterprise Standard:** Bank Mega DevOps Security & Release Governance Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-deploy`

---

## 1. Visi & Filosofi Pengiriman Perangkat Lunak Deterministik

Proses deploy manual di server produksi adalah undangan terbuka bagi *human error* dan bencana downtime.

`/vibe-deploy` merancang jalur rilis otomatis yang **deterministik, teruji melalui gerbang kualitas bertingkat, terisolasi dalam kontainer aman, dan selalu dilengkapi prosedur rollback instan tanpa downtime (*Zero-Downtime Rollback Plan*)**.

```
┌─────────────────────────────────────────────────────────────┐
│                    DEPLOYMENT AXIOM                         │
│  "Every deployment must be fully automated, immutable, and  │
│   reversible with a single rollback trigger in < 60 seconds."│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Blueprint Pipeline CI/CD Enterprise (GitHub Actions Standard)

```mermaid
flowchart LR
    COMMIT["Push / Merge to master"] --> STAGE1["1. Lint & AST Depth<br/>(groovyc / tsc / eslint)"]
    STAGE1 --> STAGE2["2. Unit & Contract Tests<br/>(Pass Rate 100%)"]
    STAGE2 --> STAGE3["3. Security & Secret Scan<br/>(Zero PII & Trivy CVE)"]
    STAGE3 --> STAGE4["4. Build Immutable Artifact<br/>(Multi-Stage Docker Image)"]
    STAGE4 --> STAGE5["5. Deploy to Staging Sandbox<br/>(Automated Smoke Test)"]
    STAGE5 --> STAGE6["6. Blue/Green Production Gate<br/>(Traffic Shift 10% -> 100%)"]
```

---

## 3. Template Standar Multi-Stage Dockerfile Aman

```dockerfile
# Stage 1: Build & Dependency Resolution
FROM node:22-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --ignore-scripts
COPY . .
RUN npm run build && npm prune --production

# Stage 2: Minimal Distroless / Alpine Runtime
FROM node:22-alpine AS runner
WORKDIR /app
ENV NODE_ENV=production
# Invarian: Jalankan sebagai user non-root
USER node
COPY --chown=node:node --from=builder /app/package*.json ./
COPY --chown=node:node --from=builder /app/node_modules ./node_modules
COPY --chown=node:node --from=builder /app/dist ./dist

EXPOSE 3000
HEALTHCHECK --interval=15s --timeout=3s --retries=3 \
  CMD wget --quiet --tries=1 --spider http://localhost:3000/healthz || exit 1

CMD ["node", "dist/index.js"]
```

---

## 4. Format Dokumen Prosedur Rilis & Rollback (`deploy-runbook.md`)

```markdown
# Production Deployment Runbook — Release v1.2.0

## 1. Pre-Deployment Verification
- [ ] Database backup snapshot terverifikasi: `pg_dump -Fc ... > backup_pre_v1.2.0.dump`
- [ ] Seluruh environment variables baru telah dikonfigurasi di Secret Vault.
- [ ] Status traffic berada di luar jam sibuk transaksi (Window: 01:00 - 03:00 WIB).

## 2. Deployment Execution Sequence
1. Jalankan migrasi database expand-and-contract: `npm run db:migrate`
2. Terapkan deployment canary (10% traffic) ke kluster production.
3. Pantau metrik error rate (HTTP 5xx) dan latensi P99 selama 15 menit.
4. Jika error rate < 0.01%, alihkan 100% traffic ke versi baru.

## 3. Instant Rollback Procedure (< 60 Detik)
**Kondisi Pemicu Rollback**:
- Error rate HTTP 5xx melonjak > 0.5% selama 3 menit berturut-turut.
- Terdeteksi kebocoran memori atau latency P99 > 2.000 ms.

**Langkah Eksekusi Rollback**:
```bash
# Kembalikan routing load balancer seketika ke target versi stabil sebelumnya
kubectl rollout undo deployment/msmile-api-production
```
```

---

## 5. Checklist Delivery /vibe-deploy

```markdown
[ ] File pipeline CI/CD (.github/workflows/deploy.yml) lolos validasi sintaks.
[ ] Dockerfile menggunakan multi-stage build dan user non-root.
[ ] Health check endpoint (/healthz) terkonfigurasi pada container.
[ ] Rencana rollback instan (< 60 detik) terdokumentasi secara definitif.
[ ] Tidak ada kredensial atau token privat yang di-hardcode di file workflow.
```

---
*Enterprise SDLC Engineering — Yerly*

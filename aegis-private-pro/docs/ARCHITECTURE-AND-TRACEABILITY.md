# AEGIS Private Pro — Mimari ve Gereksinim İzlenebilirliği

## Mimari sınır

AEGIS beş katmanlı kontrol/analiz sistemidir. BSC ilk hedeftir; diğer ağlar ayrı adapter ve kanıt decoder'larıyla çalışır. Browser Worker, UI/istemci paralelliğine yardımcı olur; sürekli RPC/WebSocket dinleme, indeksleme, queue, kimlik, secret manager ve audit backend/worker gerektirir. “Zero Backend” iddiası kullanılmaz.

## Katmanlar ve ajan sözleşmeleri

| Katman | Ajan/servis | Girdi | Çıktı | Yetki |
|---|---|---|---|---|
| L1 | Scout / Detection | RPC, logs, pending tx (destek varsa) | ham gözlem, anomali adayı | read-only |
| L1 | CBA | zaman serisi, wallet/contract geçmişi | davranış sapması + confidence | read-only |
| L1 | Bytecode Topology Discovery | source/bytecode, ABI, compiler metadata | CFG/DFG/call/storage/proxy grafı | read-only |
| L1 | Stress Test Simulator | izinli scope, fork snapshot | test raporu/regression case | local fork/testnet |
| L1 | Vulnerability Triage | Slither/Foundry/fuzz çıktısı | doğrulanmış veya hipotez bulgu | read-only |
| L2 | Deterministic State Mirror | çoklu RPC block/state | divergence/reorg/finality alarmı | read-only |
| L2 | Cross-Chain Telemetry | bridge event, source/dest tx | ilişkili cross-chain olay | read-only |
| L2 | Ontology Discovery | normalize olay örnekleri | şema önerisi/confidence | öneri-only |
| L2 | Graph Intelligence | adres, sözleşme, token, event | zaman damgalı ilişki grafı | read-only |
| L3 | Risk & Policy | bulgular, varlık etkisi, freshness | açıklanabilir risk kararı | policy |
| L3 | BSC MEV/PBS Intelligence | provider capability, quotes, fees | route comparison | prepare-only |
| L3 | Intent Builder/Simulator | tx draft, state | intent digest, gas/fee envelope | prepare-only |
| L3 | Guard/Response Planner | policy, operator approval | tek kullanımlık execution authorization | approval gate |
| L3 | Reconciliation | signer receipt, chain receipt | submitted/landed/settled state | approved intent |
| L4 | Forensics/Custody | raw events, receipts, provider metadata | hash manifest, custody log | evidence |
| L4 | Compliance Reporter | doğrulanmış facts, uncertainty labels | redacted evidence bundle | report-only |
| L5 | Orchestrator/Scheduler | agent contracts, queue, health | workflow events/SLO | control plane |
| L5 | Web Console | API, Supabase, worker health | operator dashboard | UI/control |

## Beş ek ekonomik ajan

| Ajan | Gelir/savings potansiyeli | Kanıt | Yasak |
|---|---|---|---|
| Treasury Intelligence | grants, licensing, sponsorship, consulting leads | uygunluk, başvuru, tahsilat kaydı | guaranteed grant / onaysız taahhüt |
| Quantitative Strategy Research | araştırma sinyali veya lisanslı araştırma | out-of-sample net returns, risk, drawdown | onaysız canlı işlem |
| Infrastructure Economics | doğrulanmış maliyet tasarrufu | önce/sonra faturası, SLO non-regression | ölçülmemiş provider downgrade |
| Security Research & Bounty Intelligence | yetkili bounty ödemesi | in-scope kabul edilmiş bulgu ve ödeme kanıtı | out-of-scope exploit |
| Governance & Assurance | audit/API/SaaS hizmet fırsatı | imzalı sözleşme ve tahsilat | sahte sertifika/uyum |

Sıfır maliyetli gelir garantisi yoktur. Tasarruf gelir değildir. Brüt gelir, değişken/sabit maliyet, vergi, risk sermayesi ve net katkı ayrı raporlanır.

## Gereksinim izlenebilirliği

| ID | Kaynak gereksinimi | Tasarım yanıtı | Doğrulama | Durum |
|---|---|---|---|---|
| AEGIS-REQ-0001 | BSC-first multi-agent defense | BSC adapter + 5 katman | chainId/genesis/RPC health | DESIGNED |
| AEGIS-REQ-0002 | EVM bytecode/topology discovery | CFG/DFG/call graph/proxy/storage | analyzer output + regression | DESIGNED |
| AEGIS-REQ-0003 | zero-day discovery | kanıt temelli finding/hypothesis | bağımsız tekrar üretim + disclosure | DESIGNED |
| AEGIS-REQ-0004 | synthetic stress tests | local fork/testnet only | run manifest + trace | DESIGNED |
| AEGIS-REQ-0005 | cross-chain telemetry | chain adapters + bridge correlation | source/destination proof | DESIGNED |
| AEGIS-REQ-0006 | risk-based response | explainable risk + circuit breaker | calibration/policy tests | DESIGNED |
| AEGIS-REQ-0007 | honeypot/counterattack | kaynağı koru; authorized protective response | unauthorized target interaction negative tests | REDESIGNED |
| AEGIS-REQ-0008 | Flashbots routing | chain capability registry; BSC PBS/private RPC | provider allowlist + health probe | DESIGNED |
| AEGIS-REQ-0009 | forensic graph | temporal provenance graph | deterministic replay | DESIGNED |
| AEGIS-REQ-0010 | evidence export | raw hashes, UTC, custody | SHA-256 manifest verification | DESIGNED |
| AEGIS-REQ-0011 | browser worker swarm | UI workers + backend workers | separation tests | DESIGNED |
| AEGIS-REQ-0012 | 5 income agents | treasury/quant/infra/security/governance | revenue-cost ledger | DESIGNED |
| AEGIS-REQ-0013 | 10 chains incl. Genesis | adapter registry; Genesis disabled until verified | chainId/genesis/RPC check | DESIGNED |
| AEGIS-REQ-0014 | rootless Termux | inspect-first, no-root launcher | Android ARM64 transcript | BLOCKED — device test |
| AEGIS-REQ-0015 | production readiness | CI/integration/canary/SLO/rollback | successful deploy + runtime evidence | BLOCKED — not certified |

## Kaynak kod kusurları

1. Address=string EVM checksum/hex/length doğrulamaz.
2. Hash=string 32-byte hash formatını doğrulamaz.
3. GasPrice=number floating point kullanır; fee değerleri bigint/decimal string ve birimle tutulmalı.
4. SystemState.nodes tek obje tanımlar; çoklu node için array/record gerekir.
5. zeroDayTriggers Hash[] vulnerability ID ile tx hash'i karıştırır; branded types ve evidence refs gerekir.
6. LLM JSON çıktısı güvenilmezdir; strict schema validation ve deterministik kanıt gerekir.
7. reasoning-pro model adı garanti API sözleşmesi değildir; versioned model adapter gerekir.
8. maxPriorityFeePerGas=0x0 sandwich koruması değildir; inclusion'ı azaltabilir.
9. eth_sendTransaction unlocked wallet varsayar; backend node operatör anahtarı tutmamalı.
10. graphData:any ve nodes[0] boş/bozuk graf için güvenli değildir.
11. mockGraph adli kanıt değildir.
12. riskScore=95/10 yalnızca trigger sayısına dayalıdır; kalibre/açıklanabilir değildir.
13. Orijinal akış compliance raporundan önce işlem gönderiyor; sıra analyze → prepare → approve → execute → reconcile → report olmalı.
14. Zero-backend iddiası sürekli izleme, indexing, auth, secret ve worker queue için teknik olarak yanlıştır.

## Release gate'leri

G0 kaynak bütünlüğü; G1 threat model ve mimari; G2 typecheck/lint/unit/property/dependency/secret scan; G3 RLS/policy/signer/replay/prompt-injection testleri; G4 gerçek BSC testnet RPC + ikinci provider + Supabase ingestion + worker heartbeat + Vercel preview; G5 load/soak/provider outage/reorg/recovery; G6 operatör kabulü, production secrets, staged rollout ve rollback provası.

Bir gate kaynak kodundaki iddiayla PASS olamaz.

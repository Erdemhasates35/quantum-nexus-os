# Kaynak Kayıt Defteri

## SRC-2026-12-16-001 — BSC savunma ve ajan mimarisi
Kaynak: Kullanıcının 2026-12-16 BAŞLA mesajındaki ROL VE MİSYON, OPERASYONEL PROTOKOLLER, TypeScript kodu ve beş katmanlı ajan tanımları.

Kapsam: BSC-first multi-agent defense, EVM bytecode/topology discovery, stress testing, cross-chain telemetry, honeypot counterattack concept, Flashbots routing, forensics/compliance, Discovery/CBA/Simulation, deterministic state mirror, ontology discovery, dynamic routing, counterattack engine.

Bütünlük: Kullanıcı mesajının son kısmında Katman 3 altında yalnızca “B” ile başlayan bir ajan maddesi bulunuyor ve devamı yok. Bu girdi tamamlanmamış kabul edilir. Kaynak metin bu kayıtla tanımlanmıştır; ayrı verbatim snapshot alınması ve SHA-256 manifestine bağlanması gerekir.

Dönüşüm: Orijinal fikirler silinmez. Honeypot/counterattack → yetkili koruyucu yanıt; Flashbots on BSC → provider-capability-gated BSC PBS/private-RPC adapter; zero-day → kanıt temelli finding/hypothesis.

Durum: PARTIAL — son madde tamamlanmamış.

## SRC-2026-12-16-002 — Önceki AEGIS HTML/CSS/JS konsol taslağı
Kaynak: Önceki konuşmada sağlanan HTML/CSS/JavaScript dashboard.

Bilinen görünümler: overview, agents, prompt, evidence, deploy. Bilinen UI: sidebar, topbar, network inspector, RPC request, evidence log, JSON export, HTML download, Termux install.

Bütünlük: Kaynak chains dizisinde id=fantom civarında kesilmişti. Tam dosya baytları/sonraki satırlar mevcut kaynak snapshot'ında yok.

Durum: INCOMPLETE — tam HTML dosyası tekrar alınmalı; eksik devam tahmin edilmemeli.

## SRC-2026-11-06-001 — Quantum Nexus OS v16 swarm execution contract
Kaynak: GitHub Erdemhasates35/quantum-nexus-os, docs/architecture/v16-swarm-execution-contract.md.
Kapsam: 60-role model, evidence state machine, wallet safety, chain-specific architecture, live gating.
Not: Bu belge referans mimaridir; AEGIS'in çalışan ajanları olduğunu kanıtlamaz.

## SRC-2026-11-24-001 — Nexus telemetry status
Kaynak: GitHub Erdemhasates35/quantum-nexus-os, docs/NEXUS_TELEMETRY_STATUS.md.
Tarih: 2026-11-24. Daha yeni Supabase envanterinde farklı aktif proje görüldüğünden bu eski proje durumu güncelmiş gibi kullanılmaz.

## Koruma kuralı
Yeni kaynak önce verbatim saklanır, SHA-256 hash üretilir ve kaynak ID atanır. Daha sonra normalized requirements ve corrected implementation hazırlanır. Kısmi kaynak hiçbir zaman tam olarak işaretlenmez.

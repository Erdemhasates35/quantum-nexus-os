# AEGIS Private Pro

**Durum:** Mimari temel / envanter aşaması. Üretim dağıtımı henüz sertifikalandırılmamıştır.

AEGIS Private Pro; yetki temelli, çok zincirli güvenlik gözlemlenebilirliği, akıllı sözleşme güvenlik araştırması, risk kontrolü, olay müdahalesi ve dijital adli bilişim platformudur. İlk operasyonel öncelik BNB Smart Chain'dir. Hedef zincirler: Ethereum, BSC, Base, Polygon, Arbitrum One, Optimism, Avalanche C-Chain, Solana, Fantom ve yapılandırılabilir Genesis/Genesis Smart Chain.

## Değişmez mühendislik kuralları

- Kullanıcı kaynakları verbatim saklanır; sessizce düzeltilmez, silinmez veya birleştirilmez.
- Kaynak, normalize gereksinim, tasarım, uygulama ve test kanıtı ayrı tutulur.
- Varsayılan mod salt-okunur gözlemdir. Private key/seed phrase toplama, yetkisiz imzalama, fon taşıma, exploit dağıtımı, misilleme ve honeypot karşı saldırısı yoktur.
- On-chain state değiştiren koruyucu eylem; intent-bound, süreli operatör onayı ve bağımsız policy gate gerektirir.
- Stres testleri yalnızca local fork, izole testnet veya açıkça yetkilendirilmiş kapsamlarda yapılır.
- Kayıtlı ajan çalışan ajan değildir. Simülasyon gönderilmiş işlem değildir. Tx hash settlement kanıtı değildir. Gerçekleşmiş gelir finalized zincir kanıtı ve bakiye mutabakatı ister.
- Mock telemetri, uydurma metrik, sahte test, placeholder entegrasyon veya kanıtsız zero-day iddiası yoktur.
- Termux desteği root'suzdur. Önce denetim; su yok; mevcut dosyaları silme/üzerine yazma yok.

## Beş katman

1. Keşif ve sözleşme zekâsı
2. Zincir veri alımı, deterministik durum ve grafik belleği
3. Risk politikası, operatör kontrollü yanıt ve işlem güvenliği
4. Adli bilişim, delil bütünlüğü ve uyum
5. Web konsolu, kimlik, denetim ve orkestrasyon

EVM ve Solana ortak orkestrasyon kullanabilir; ancak işlem modeli, finality, adres türleri, RPC adaptörleri ve kanıt decoder'ları zincire özel kalır.

## Repo yerleşimi

- source/: kaynak snapshot ve bütünlük kayıtları
- docs/MASTER-PRO-PLUS-TR.md: ana sistem promptu
- docs/ARCHITECTURE-AND-TRACEABILITY.md: katmanlar, ajanlar, gereksinimler, release gate'leri
- docs/RESEARCH-BASELINE.md: teknik referanslar ve doğrulanmış sınırlar
- app/: web uygulaması (sonraki uygulama aşamasında)
- worker/: uzun ömürlü chain watcher ve analiz worker'ları
- tests/: unit, contract, integration, security ve replay testleri

## 2026-12-16 doğrulanmış başlangıç envanteri

- GitHub: Erdemhasates35/quantum-nexus-os; temel dal: aegis/private-pro-foundation-20261216.
- Supabase: quantum-nexus-mesh-control-plane, ref ocausuhwxvwbwcpbbzds, PostgreSQL 17, ACTIVE_HEALTHY.
- Bağlı Supabase projesinde 10 agent_registry satırı ve 55 agent_runs satırı var; telemetry_events, integration_status ve workflow_jobs tabloları sıfır satır gösteriyor. Bu sayılar canlı worker kanıtı değildir.
- Vercel quantum-nexus-os projesi live=false; en son deployment CANCELED.
- GitHub PR #71 merged; PR #57 açık, Draft ve mergeable=false. Yeni CI kanıtı olmadan birleştirilmez.

Bu envanter anlık durum fotoğrafıdır; production-ready sertifikası değildir.

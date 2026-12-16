# AEGIS Private Pro — Araştırma ve Teknik Referans Tabanı

Araştırma tarihi: 2026-12-16. Kaynaklar teknik kararları destekler; uygulamanın test edildiği anlamına gelmez.

## BNB Smart Chain / RPC
- BNB Chain JSON-RPC: https://docs.bnbchain.org/bnb-smart-chain/developers/json_rpc/json-rpc-endpoint/
- Mainnet chainId 56 (0x38), Testnet 97 (0x61).
- Resmi doküman public endpoint rate limitini 10K/5min olarak listeler.
- Bazı resmi mainnet endpointlerinde eth_getLogs kapalıdır; yoğun log ingestion için WebSocket veya uygun sağlayıcı gerekir.
- BSC Geth API'leriyle büyük ölçüde uyumludur; finality ve bazı API davranışları farklıdır.

## BSC MEV/PBS
- BNB Chain MEV User Guide: https://docs.bnbchain.org/bnb-smart-chain/validator/mev/user-guide/
- BNB Chain MEV overview: https://docs.bnbchain.org/docs/mev/overview/
- BSC PBS ve builder/private-RPC ekosistemine sahiptir. BSC için Flashbots Ethereum RPC'si varsayılmaz.
- Private RPC işlemi daha az tarafa açabilir; provider güven modeli, fallback davranışı, inclusion ve ücret koşulları ayrıca doğrulanır.

## Flashbots
- Quick Start: https://docs.flashbots.net/flashbots-protect/quick-start
- Overview: https://docs.flashbots.net/flashbots-protect/overview
- Belgelenen Protect RPC https://rpc.flashbots.net/fast, Chain ID 1 / Ethereum mainnet'tir.
- Belgelenen gönderim yöntemleri eth_sendRawTransaction ve eth_sendPrivateTransaction'dır.
- Bu kaynaklar Flashbots Protect'in BSC endpoint'i olduğunu doğrulamaz.

## Smart-contract security
- OWASP Smart Contract Top 10 (2025): https://scs.owasp.org/sctop10/archive/2025/Top10%3A2025/
- OWASP Smart Contract Top 10: https://owasp.org/projects/smart-contract-top-10
- Erişim kontrolü, oracle manipulation, logic errors, input validation, reentrancy, unchecked external calls, flash-loan attacks, integer overflow/underflow, insecure randomness ve DoS riskleri test matrisine girer.
- OWASP Top 10 (web): https://owasp.org/www-project-top-ten/

## Tasarım kararları
1. Flashbots Protect BSC için varsayılan değildir; chain/provider capability registry zorunludur.
2. RPC method desteği, rate limit ve WebSocket özellikleri canlı health probe ile doğrulanır.
3. Tespit modeli zero-day üretmez; kanıtla desteklenen finding veya araştırma hipotezi üretir.
4. AI çıktısı tek başına risk verdict, execution authorization veya compliance conclusion değildir.
5. Mainnet stres testi yapılmaz; local fork/testnet ve yetkili kapsam kullanılır.
6. Forensic export, ham kaynak, hash, parser sürümü, UTC zaman, finality ve custody kaydı olmadan adli delil olarak etiketlenmez.

## Bilimsel raporlama
Model performansı; veri kümesi sürümü, etiketleme yöntemi, zaman penceresi, precision/recall, PR-AUC, calibration, false-positive rate, confidence interval ve bağımsız tekrar üretimle raporlanır. Dünyada ilk, %100, sıfır kayıp ve teorik sınırların ötesi iddiaları bağımsız kanıt olmadan kullanılmaz.

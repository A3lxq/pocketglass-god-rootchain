# Pocketglass -- DriftwoodPay Enterprise (Full Chain Capstone)

![banner](banner.jpeg)

**Difficulty: God tier.** Final box of **Pocketglass**. The same
unrestricted deep-link WebView bridge pattern from the veteran box
leaks a config file pointing at an internal reporting microservice and
its API key. That service has its own bug -- an SSRF in its chart-image
fetcher that forwards an internal-caller header to whatever URL it's
given -- and the real admin API only trusts requests carrying that
header, which only the reporting service (or anyone pivoting through
its SSRF) can produce. No emulator needed throughout. 10 real flags,
no decoys: deep link -> local file read -> internal service pivot ->
SSRF -> admin network segmentation bypass -> full admin account
takeover.

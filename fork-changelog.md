### v1.1.0 (2026-12-22)
- Synced with upstream Grocy 4.8.1 (was based on 4.6.0) (#24)
  - Upstream 4.7.0 reorganised authentication middleware: review `AUTH_CLASS` in `config.php`, and all web sessions are invalidated (log in again)
- Docker image now builds on Node 24, required by the updated barcode scanner library (#25)
- CI: image build now runs on every pull request; publishing to GHCR only happens after a green build, on master/develop/version tags (#26)
- CI: pushing a version tag now creates a GitHub Release with these notes (#28)

### v1.0.1 (2026-11-04)
- Hardening: disabled PHP session upload progress (#20)

### v1.0.0 (2026-08-27)
- First tagged release of the fork, based on upstream Grocy 4.6.0
- Added a note on the About page that this is the patched fork, plus this Fork changelog tab (#15)
- Credited the fork maintainer in the About page footer (#15)

### 2026-08-26
- Fixed: barcode scan was silently doing nothing on the Purchase page (#14)

### 2026-08-18
- Code-review hardening pass before go-live (#13)

### 2026-08-14
- Auto-copy a product's Brand userfield onto new stock entries when it's added, instead of typing it in by hand (#2, #3)
- Track Variant alongside Brand the same way (#4)
- Pre-fill the Brand/Variant fields on the Purchase page from the scanned barcode (#5)
- Auto-fill Brand when a brand-new product is created straight from a barcode scan (#10)
- Show a per-product Variant breakdown on the stock overview page (#9)
- About page now shows the fork's actual build commit, not just the pinned upstream version (#6, #7, #8)

### 2026-08-13
- Added containerized Docker build with CI images published to GHCR on every push (#1)

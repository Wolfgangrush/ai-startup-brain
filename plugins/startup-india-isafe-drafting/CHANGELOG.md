# CHANGELOG

## [0.1.0] — 2026-05-19

### Added
- Initial release: 6-agent drafting pipeline
- `isafe-inr` case-type skill: iSAFE (CCPS) for INR investment route
- `isafe-foreign` case-type skill: iSAFE (CCPS) for foreign investment route with FEMA Rule 21 FMV
- CCPS conversion mechanics: trigger events, valuation cap, discount rate, long-stop date
- Section 42 Private Placement compliance: 200-person cap, PAS-3, MGT-14
- FEMA Rule 21 FMV computation: DCF and NAV methodologies
- FC-GPR filing stub for foreign investment route
- RBI Master Direction sectoral cap check (automatic route eligibility)
- FEMA currency-watch: "Currency last verified: 2026-05-19" in all FEMA-touching skills
- 4-state stamp duty overlay (Article 5 / Article 27 ambiguity flagged)
- Reuses `_startup_drafting_base` from sibling Plugin 1
- Rule 36 firewall compliance
- QUALITY_GATE_AUDIT.md with 6-gate PASS verification

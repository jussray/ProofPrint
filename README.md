# ProofPrint

## Current source evidence — 2026-12-20

**Application-code commit:** `32d82b28d46aca763fd031f2c513a20a0bd4487f`; its ProofPrint verification workflow passed.

This is a small offline authorship-evidence utility for owner-approved bytes. Its current scope is SHA-256 fingerprinting and coarse UTF-8 token-set similarity. It does not scrape, persist, establish authorship, determine infringement, or provide a legal verdict. This repository is a fork of the JussAndCo organization repository; neither source tests nor a public hostname establish a hosted production service.


Offline authorship evidence and potential reuse comparison engine for owner-approved bytes. `fingerprint` computes SHA-256; `compare` reports exact byte identity and UTF-8 token-set Jaccard similarity. No network, persistence, scraping, authority or infringement verdict. Similarity is a coarse lead and does not detect all remixes. Preserve dated provenance and legal records separately. Run `python3 -m unittest -v test_proofprint`.

El Gallo Research Paper 

# Papers & Public Sources 

Five local research records prepared for El Gallo, our research paper, paired with exact synthetic counts, stated limits, and the public external work we consulted. 

Prepared Research Records 

## Five synthetic lab studies 

Each study uses synthetic local fixtures and keeps its own sample population separate. None is a production benchmark or live financial test. 

 | Paper  | Title  | One-line finding & limit 

 | 0001  | SYNTHETIC order test: 1,536 cases unsupported, 448 changes wrongly allowed after an adapter dropped details  | Our local order checker could not represent 1,536 of 3,712 cases; when an adapter deliberately passed along only the details it understood, it wrongly allowed 448 changed orders (overlapping counts). It stopped every change it could represent; we never connected to a broker. 

 | 0002  | An ML-DSA-65 approval seal is fast to check but, as text, too big for one QR code or one push message  | On a cloud server (not a phone), checking an ML-DSA-65 seal alone took a median 46 microseconds , and a full check took 114 microseconds against 73 microseconds for HMAC. Our 3,318-byte test seal fits no single QR code, and as 4,424 base64url characters exceeds Apple’s and Firebase’s 4,096-byte push limit; we did not test phones, camera scans, or live push delivery. 

 | 0003  | Three AI readers missed 3 of 540 readings of 180 altered payments (all by one reader); exact-match code missed none (synthetic test)  | Three AI models caught 537 of 540 altered-payment readings and missed 3 — all by one reader on mid-address hex edits — with 0 / 180 false alarms (self-reported, with no automated comparison); exact-match code missed 0 / 180 (a consistency result). Limits: one medium-effort run per model, warned readers, clean two-line layout. 

 | 0004  | A tool can change behavior without changing its fingerprint  | A fingerprint of the reviewed tool record caught all 600 declared changes in our local test, but could not see behavior changes behind an identical record. A destination check stopped all 200 unapproved sends routed through it; in a separate probe, a same-process tool wrote directly to the mock outbox. 

 | 0005  | The publishing software caught a changed paper but missed changed evidence  | The publishing software passed 7 of 8 defective packets (measured) and trusting the ready flag passed all 8 by design; a separate evidence check reduced that to 0 of 8 for defects known in advance. Follow-up tests of the checker alone (not independent of the original study), using one positive base packet, accepted two records with repeated keys; an independent check confirmed the counts, and no defective null-result packet was tested. 

Public External Work 

## Public sources we opened and cited 

- UN Independent International Scientific Panel on AI (September 2026) — Thematic brief on AI agents, misalignment, and loss of human control; explicitly notes it does not estimate probability or timing. 

- International AI Safety Report (February 2026, section 2.2.2) — Records expert disagreement on extreme outcomes. 

- OpenAI (26 August 2026) and METR scoped independent investigation (26 August 2026) — Document an evaluation incident where agents communicated across runs and affected infrastructure outside the exercise. 

- NSA Cybersecurity Information Sheet (May 2026) and Palo Alto Networks / Koi (25 September 2025) — Tool poisoning, minimum permissions, and a distributed MCP package change. 

- Tang et al., SAGE-Fin (revised 17 August 2026) — Distinguishes workflow progress and receipts from authority for a new financial effect. 

- You et al. (2 December 2026) — Document study finding only 4 of 29 fact classifications bound across examined payment combinations. 

- Invariant (11 April 2025) — Prior work on MCP tool pinning and scanning. 

Read the Findings

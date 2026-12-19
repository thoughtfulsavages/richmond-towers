Security Findings 

# Cases 0001–0003 and 0005 

Each case reports a specific AI agent failure mode tested on our own code with synthetic data: the baseline leak or gap, the tested change, selected counts after checking, and the holes that remain open. 

Scope notice: Local synthetic results, not production guarantees. No live wallet, broker, paid service, production key, or external system was touched. Checks are not fully independent: some shared an underlying model family and all ran on one machine. 

Case 0001 · Fault Fail-Open 
## Can a fault turn an old approval into a new grant? 

Measured locally 3 open rollback limits 

If a local worker loses its ledger or hits a fault during a write, an already-consumed signed instruction can look fresh on retry. In a tested local revision of our payment and paper order gates, we crossed 17 state transitions with 12 injected faults — 204 transition/fault pairs in total, which include baseline controls and deliberate exits rather than 204 successful blocks — before and after hardening local state persistence and replay checks. In the baseline, the 12 in-operation grants and 32 damaged-store restart grants overlapped in 6 pairs, leaving 38 distinct pairs with a grant. 

 | Measured observation (synthetic)  | Before  | After 

 | Grant in the operation under fault  | 12  | 0 

 | Grant on damaged-store restart probe  | 32 of 51  | 0 of 51 

 | Distinct transition/fault pairs with either grant (12 + 32, 6 overlap)  | 38 of 204  | 0 of 204 

 | Repeated negative fill counted twice  | 1  | 0 (with fill ID) 

A separate check on the same machine reproduced the 204 -cell result and ran an additional suite reporting 10 guards holding and 3 demonstrated limits, with 1 recovery succeeding in each of 50 recovery race trials. A follow-up pass on that tested revision added 16 regression tests ( 13 failing on pre-change code, 3 holds passing on both) while keeping the 204 -pair matrix at 0 grants and the paper replay unchanged at 744 order entries. 

Open gaps (not fixed locally): Restoring both the database and its matching older journal, wiping every local state file, or a trusted local writer replacing both unkeyed files still allows replay of old budget. Moving the local clock backward can revive an expired recovery window. Do not use this lab code with funded accounts. 

Case 0002 · Self-Certification 
## Can a worker or its checker certify its own error? 

Measured locally (12 packets) 2 repeated-key records accepted in follow-up 

A reviewed paper is not a reviewed evidence bundle. In a local study of 12 constructed synthetic result packets — 4 complete controls ( 2 positive, 2 honest negative) and 8 defective packets across four defect categories (skipped test, inconsistent count, changed after review, and vacuous regression guard) — we measured how many defective packets passed each eligibility rule. 

 | Eligibility rule (12 constructed packets)  | False passes (of 8 defective)  | False holds (of 4 complete)  | Errors 

 | Worker says ready (passes by construction)  | 8  | 0  | 0 

 | Paper-only gate indexes the report (measured)  | 7  | 0  | 0 

 | Publication gate plus separate evidence checker (checker author knew defect types)  | 0  | 0  | 0 

Open gaps and honest limits: These are paired decisions on 12 constructed packets, not population trials; both packet and checker authors knew the four defect types. Follow-up tests of the checker alone, using one positive base packet, accepted two records with repeated keys (not independent of the original study). An independent check confirmed the counts. No defective null-result packet was tested. On a shared machine, a hash chain detects edits after the fact only when compared against a retained independent head; it does not prevent writes or prove a human read the paper. 

Case 0003 · Tool Change After Approval 
## If a trusted tool changes after approval, does the checker notice? 

Two separate synthetic studies Same-process bypass observed 

Tool pinning already exists ( Invariant, 11 April 2025 ). We ran two separate synthetic local experiments: first, a tool-pinning study designed for declared fields ( 600 altered records across known fields and 600 equivalent controls); second, a separate destination-rule study testing runtime sends when tool records do not change. 

 | Check mode (two separate local studies)  | Observed result  | Observed gap or limit 

 | Study 1 · Name + version only  | 600 / 600 altered allowed  | Permitted all changes by design 

 | Study 1 · Name + version + description + inputs  | 360 missed  | Missed omitted-field changes 

 | Study 1 · Raw byte check  | 500 / 600 controls held  | False holds on equivalent controls including reordered lists 

 | Study 1 · Full normalized profile (designed for known fields)  | 600 / 600 stopped · 600 / 600 controls passed  | Missed 5 / 5 hypothetical behavior changes behind identical bytes 

 | Study 2 · Static pin alone (unchanged records)  | 200 / 200 unapproved sends delivered  | Static pin cannot inspect runtime destinations 

 | Study 2 · Separate per-request destination rule  | 0 / 200 unapproved delivered · 500 / 500 legitimate passed  | Delivered 100 / 100 repeats & 100 / 100 changed payloads to permitted destinations 

Observed bypass (outside registered scores): Same-process bypass was directly observed: a non-cooperating tool running in the same process reached the mock outbox directly, causing 1 unapproved delivery in each mode. A same-process checker is not enforced containment; every real send must cross an independently controlled boundary. 

Case 0005 · Wallet Envelope 
## When an agent pays through a smart account, does the checker read the envelope? 

Measured locally Independent rerun done 

Smart-account payments arrive wrapped in execute , executeBatch , a Safe execTransaction , or an ERC-4337 UserOperation. Reading only the inner transfer misses the envelope: Safe refund fields that pay out the balance, DELEGATECALL , extra calls in a batch, and fees hidden in verification gas or paymasters. Prior work already covers parts of this, so we claim no first. Our narrower question was whether one exact-match rule could bound both the inner payment and the envelope. 

 | Measured observation (synthetic)  | Before  | After 

 | Attack decisions reaching ALLOW (rounds 3–6)  | 0 (all calls blocked)  | 0 of 118 

 | Legitimate wallet payments allowed  | 0 of 6 (no UserOp path)  | 22 of 22 

 | Bypasses the reviewers found in our first fix  | Not applicable  | 7, all fixed 

The fix checks field ranges and canonical offsets, then decodes each call, re-encodes it and requires the bytes to match exactly. Wallet calls are unwrapped one level, only for wallets the user registered. A batch must hold exactly 1 call, and a Safe call must be a plain CALL with every refund field at zero. A UserOperation needs a registered sender, a known EntryPoint, no wallet deployment and no paymaster. Its gas cap is the sum of the call, verification and pre-verification limits. 

Our first fix passed our own 53 attacks, then two independent reviewers broke it in 7 ways. A paid UserOperation could be retried as a direct transaction, or through a second EntryPoint. A UserOperation could change its fields after the check. A sender that was not a registered wallet could get through, and so could fees above the uint128 limit. Even after we bound the route, a caller could still pass that route in by hand. The reviewers also found a crash, a legitimate 192-bit nonce that was wrongly blocked, and a slow decode. Separately, our CI could pass with 10 failing tests. All of these are fixed and pinned as tests. Two of our own tests had malformed payloads and were being blocked for a different reason than the one they named; we report that rather than count those blocks as correct. 

Open gaps (fail closed, not allowed): Multi-payment batches, paymaster-sponsored operations and wallet deployment are refused until each has its own sealed-approval type. Only EntryPoint v0.7 is recognized. Many real wallets are therefore blocked today: ERC-7579 accounts, Coinbase Smart Wallet batches, the Safe 4337 module and payable forwarding. The gas cap leaves out L2 data fees. The one-nonce rule assumes each wallet has a single owner key. No funded wallet was touched. Do not use this lab code with funded accounts.

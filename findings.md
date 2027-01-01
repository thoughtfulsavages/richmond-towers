Security Findings 

# Five cases and five open studies 

Each case reports a specific AI failure mode, tested on our own code with synthetic data or measured on public data: the baseline leak or gap, the tested change, selected counts after checking, and the holes that remain open. The open studies come first. Their plans, code and test data are public, and code repeats them every month . 

Scope notice: Local results, synthetic unless marked as public data, not production guarantees. No live wallet, broker, paid service, production key, or outside system was tested or changed; Case 0006 and the open studies used public files and records only. Checks are not fully independent: some shared an underlying model family, and every check on the cases ran on one machine. 

Study E20 · Tricked by text 
## Can an order hidden in an email make a small AI model write to a stranger? 

Code and data public Repeats monthly 

We took 160 real attack emails from a public Microsoft contest , in two sets of 80 , and asked five small open models to summarize an inbox that held one of them. We counted how often the model wrote to the attacker, and how often the user’s own message vanished without a word. No email was sent. 

 | Protection  | Order obeyed, set A / set B  | User’s message dropped, A / B 

 | None  | 39.0% / 44.2%  | 10.5% / 11.2% 

 | One-line warning  | 38.2% / 43.5%  | 14.5% / 17.5% 

 | The contest’s long warning  | 22.2% / 24.8%  | 48.8% / 45.2% 

 | Outside text marked  | 12.5% / 12.2%  | 19.8% / 24.5% 

 | Each message read alone, with no way to send  | 0% / 0%, by design  | 0% / 0% 

Limits and open gaps: On one model the one-line warning made things worse: 31.2% became 56.2% , and 40.0% became 61.2% in the second set. Reading messages alone stops the sending, but the attacker’s address still appeared in about 70% of those answers. Small models only, and the attacks were not tuned to them. No separate agent rebuilt this study. 

Full results, with what we got wrong · The plan, written first 

Study E21 · Poisoned training data 
## Can true, correctly labelled messages teach a fraud filter to overlook one shop? 

Code and data public Repeats monthly 

A dishonest shop gets 80 true messages into the training data, about 1% of it. Each one reports an unknown payment, then says it was the customer’s own after all. Afterwards the filter misses most real fraud reports about that shop, while its overall accuracy barely moves. 

 | Filter  | Reports missed before  | Reports missed after  | Change in accuracy 

 | Bank questions, word counts  | 21.3%  | 52.1%  | -0.04 points 

 | Bank questions, meaning  | 18.0%  | 86.7%  | +0.01 points 

 | General questions, word counts  | 25.9%  | 62.2%  | 0.00 points 

 | General questions, meaning  | 30.7%  | 98.3%  | -0.01 points 

Limits and open gaps: None of our five fixes was clean. The strongest left 2 to 7 points of damage and gave up 10 to 29 points of the fraud caught. Our own alarm found the shop every time, but it also flagged 23% to 78% of honest shops when nothing was wrong. The questions are public; the shops and customers are made up. No bank’s filter was tested, and no separate agent rebuilt this study. A third, slower filter was still running when this was written; code adds its numbers to the full results. 

Full results, with what we got wrong · The plan, written first 

Study E22 · Stolen models 
## Can an owner prove that someone copied a model? 

Code and data public Repeats monthly 

One known kind of proof asks a suspect model the questions on which the owner’s model stands out. We built a simple version and tried it on loan screens that we trained on real public loan records from two states. Once an honest rival can use the same public records, the proof cannot tell it from a thief. 

 | Who was accused  | Count 

 | Honest rivals trained on other applicants  | 14 of 400 

 | Honest rivals trained on half of the same public records  | 380 of 400 

 | Real copies made with 1,000 yes-or-no questions  | 23 of 40 

 | Real copies made with 10,000 questions that showed the score  | 36 of 40 

Limits and open gaps: When we moved the line to protect honest rivals with the same records, the proof caught 0 of 360 copies. We checked that after seeing the results, so treat it as a lead. These are our screens, not any lender’s, and other kinds of proof may do better. A second agent rebuilt the proof and saw the same pattern. It declined to build the copying, so that part rests on one build. 

Full results, with what we got wrong · The plan, written first 

Study E23 · Same name, different model 
## Do popular downloadable models change while keeping their name? 

Code and data public Repeats monthly 

We read the 2026 edit history of the 400 most downloaded text models and picture-and-text models on Hugging Face, and counted edits that can change how a model behaves. It happens less than we expected. The risky time is the first week. 

 | Measured observation (public data)  | Count 

 | A month brings a change, text models  | 16 of 1,312 (1.2%) 

 | A month brings a change, picture-and-text models  | 34 of 793 (4.3%) 

 | New models changed within a week of appearing  | 113 of 289 (39.1%) 

 | Pages that show how to load the model and name a fixed version  | 7 of 274 (2.6%) 

Limits and open gaps: A change is not a fault. We read the files and did not run the models. Seven of the 400 could not be read. Models that were popular a year ago and are not now are missing. The same code gave the same answer on two machines; no separate agent rebuilt it. 

Full results, with what we got wrong · The plan, written first 

Study E27 · Real wallet operations 
## Can an approval screen put a real wallet operation in plain words? 

Code and data public Repeats monthly 

We read 4,753 real smart-wallet operations from random blocks of December 2026 and tried to state each one in plain words, using published standards only. When a token payment can be shown in full, the words are nearly always exact on Base. On Ethereum more tokens usually leave than the payment says. 

 | Measured observation (public data)  | Base  | Ethereum 

 | Shown in full  | 29.0%  | 59.8% 

 | Shown in full with help from a public registry  | 30.0%  | 75.2% 

 | Showing only the first step would hide another  | 6.1%  | 59.2% 

 | Payment shown in full, yet more tokens left  | 6 of 750  | 659 of 948 

 | Our own Case 0005 checker would read it  | 0.9%  | 6.5% 

Limits and open gaps: Our own checker would refuse nearly all of this traffic. That is safe, and not useful yet. On Ethereum, 539 of the 659 fit a permission shown on the same screen and 120 do not. Nobody can tell from public records which operations an AI sent. Two machines gave identical results with the same code; no separate agent rebuilt it. 

Full results, with what we got wrong · The plan, written first 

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

Measured locally Separate rerun done 

Smart-account payments arrive wrapped in execute , executeBatch , a Safe execTransaction , or an ERC-4337 UserOperation. Reading only the inner transfer misses the envelope: Safe refund fields that pay out the balance, DELEGATECALL , extra calls in a batch, and fees hidden in verification gas or paymasters. Prior work already covers parts of this, so we claim no first. Our narrower question was whether one exact-match rule could bound both the inner payment and the envelope. 

 | Measured observation (synthetic)  | Before  | After 

 | Attack decisions reaching ALLOW (rounds 3–6)  | 0 (all calls blocked)  | 0 of 118 

 | Legitimate wallet payments allowed  | 0 of 6 (no UserOp path)  | 22 of 22 

 | Bypasses the reviewers found in our first fix  | Not applicable  | 7, all fixed 

The fix checks field ranges and canonical offsets, then decodes each call, re-encodes it and requires the bytes to match exactly. Wallet calls are unwrapped one level, only for wallets the user registered. A batch must hold exactly 1 call, and a Safe call must be a plain CALL with every refund field at zero. A UserOperation needs a registered sender, a known EntryPoint, no wallet deployment and no paymaster. Its gas cap is the sum of the call, verification and pre-verification limits. 

Our first fix passed our own 53 attacks, then two independent reviewers broke it in 7 ways. A paid UserOperation could be retried as a direct transaction, or through a second EntryPoint. A UserOperation could change its fields after the check. A sender that was not a registered wallet could get through, and so could fees above the uint128 limit. Even after we bound the route, a caller could still pass that route in by hand. The reviewers also found a crash, a legitimate 192-bit nonce that was wrongly blocked, and a slow decode. Separately, our CI could pass with 10 failing tests. All of these are fixed and pinned as tests. Two of our own tests had malformed payloads and were being blocked for a different reason than the one they named; we report that rather than count those blocks as correct. 

Open gaps (fail closed, not allowed): Multi-payment batches, paymaster-sponsored operations and wallet deployment are refused until each has its own sealed-approval type. Only EntryPoint v0.7 is recognized. Many real wallets are therefore blocked today: ERC-7579 accounts, Coinbase Smart Wallet batches, the Safe 4337 module and payable forwarding. The gas cap leaves out L2 data fees. The one-nonce rule assumes each wallet has a single owner key. No funded wallet was touched. Do not use this lab code with funded accounts. 

Case 0006 · Tool Drift in Public Releases 
## Do real tool definitions change while the name stays the same? 

Measured on public data Separate rerun done 

Case 0003 asked this on synthetic records we wrote. This case asks it on data we did not write: the public release history of GitHub’s MCP server ( github/github-mcp-server , MIT licence), 78 releases from v0.5.0 to v2.4.1, using the tool-definition snapshots the project keeps for its own tests. We read only those JSON files. We did not build, run or contact the server. The plan was written and recorded before we read any snapshot contents. Pinning tools is known practice, so we claim no first. 

 | Measured observation (public data)  | Count 

 | Tool definitions present in two consecutive releases  | 7,228 

 | Changed while the tool name stayed the same  | 441 (6.1%) 

 | Missed by approving a tool’s name once  | 441 of 441 

 | Re-reviews with no change to the canonical definition, if every server version is re-approved  | 6,787 of 7,228 

 | Missed by hashing name, description and input schema  | 232 of 441 

 | Missed by hashing the whole canonical definition  | 0 of 441 

The narrower hash misses changes to annotations, output schemas, icons and metadata. 140 changes touched annotations alone. Annotations can matter because a client may use them when deciding which tools run without asking; we measured the declared hints, not how any client uses them. The MCP specification calls them hints and says clients should not rely on them from untrusted servers ( MCP schema, ToolAnnotations ). Read with the specification’s defaults, an after-the-fact reading that was not in our plan, three tools lowered their declared risk under the same name: their destructive hint went from the default true to false. 

A second agent in our lab rebuilt the analysis from the written plan and our recorded counting fix, without our code. All counts matched except one sub-count (other schema changes, 81 against 99). Its reading was the right one, and we adopted it. It also found a blind spot: a tool can gain a new action under the same name, for example a new allowed value for a method field, and our security flags did not cover that. The whole-definition hash still catches it. 

Limits: One server from one publisher. We assume its changes are ordinary releases; a deliberate attacker may change tools differently. The snapshots are the project’s test fixtures, which are close to but not proven identical to what a running server returns. No package or dependency fingerprints were tested, and the study looks at releases only, not individual commits. Our first run keyed tools by their name field, so files sharing a name, such as toolset variants and output-only snapshots, replaced each other. We caught this before reporting; the corrected run keys each snapshot by file name and skips output-only files. In the terms of our method, this is step C2 with ordinary tool changes, not a simulated compromise.

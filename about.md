# What Richmond Towers is, and how our research is different

Richmond Towers, 1 January 2027. The same text as https://towers.jqfreeman.com/about.pdf

Richmond Towers is an AI security lab. We look for the ways AI systems can be broken, tricked or misused. We test them on our own code and on public data, then publish what held, what failed and what is still open. AI that handles money is one part of that work.

**What we do.** We pick one specific way an AI system could cause harm, reproduce it safely, fix it in code, then attack the fix. We test only our own systems and public data.

**What is different.** We publish what gets past our own fixes. In all four cases where we built one, later checks found a way around it or a limit.

**Where others are ahead.** Other groups work at a far larger scale. “Where others do the same, or are ahead” names them.

## What we look at

| Area | The question we ask | What we have published |
| --- | --- | --- |
| Tools | Is the tool your AI uses today still the one you reviewed? | Cases 0003 and 0006, and the journal |
| Approvals | Did the system do what a person approved, and only once? | Cases 0001 and 0005, and three papers |
| Evidence | Can an AI approve its own mistake? What holds after a crash? | Cases 0001 and 0002 |
| Money | Can an AI be led to pay the wrong person, or to pay twice? | Cases 0001 and 0005, and study E27 |
| Tricks in text | Can words in an email take over an AI? | Study E20 |
| Training data | Can someone teach an AI to overlook them? | Study E21 |
| Models | Was it stolen? Is it still the one you tested? | Studies E22 and E23 |
| Known threats | Which new flaws and attack methods have been recorded for AI? | The journal |

## What we have found so far

Five cases are public. The first four ran on our own code with made-up data. Case 0006 used public files from GitHub. Case 0004 has not been published.

| Case | Question | What we measured | Still open |
| --- | --- | --- | --- |
| 0001 | Can a fault make an old approval count again? | Before the fix, 38 of 204 pairings of a step and a fault let new spending through. After it, none did. | Bringing back an old copy of the records, or wiping them, still lets old spending repeat. So does a trusted program that swaps them. |
| 0002 | Can an AI, or its checker, approve its own mistake? | Checking only the written paper let 7 of 8 faulty sets of results through. Adding a separate check of the evidence let none through. | The checker’s author knew the types of fault. Later tests got two records past it that listed the same field twice. |
| 0003 | If a tool changes after approval, does the check notice? | Comparing the full definition stopped 600 of 600 changes. Comparing only the name and version stopped none. | It cannot see new behavior behind an unchanged definition. A tool running in the same program went around the check. |
| 0005 | When an AI pays through a smart wallet, is everything around the payment checked too? | In 118 decisions on attack payments, none was allowed. All 22 legitimate payments went through. | Many real wallets are refused for now. The fee limit leaves out some network fees. |
| 0006 | Do real tools change while the name stays the same? | 441 of 7,228 definitions (6.1%) changed under the same name across 78 releases of GitHub’s tool server. | It covers one server from one publisher. The files are GitHub’s own test copies, so a running server could differ. |

El Gallo, our research paper, has five studies. Two are Cases 0002 and 0003. The other three are about approvals. In one of them, three AI models each checked 180 altered payments. Together they missed 3 of 540, and exact-match code missed none of the 180.

**Case 0006: how many of the 441 changes each check missed**

- Approve the name once: 441
- Fingerprint of the name, description and inputs: 232
- Fingerprint of the whole definition: 0

A fingerprint is a short code worked out from a text. If the text changes, so does the code.

## Limits of our own work

- We are a small lab. Second checks are done by other AI agents in the lab. Some share a model family, and all checks on these cases ran on one machine. That is not an outside audit, and nobody outside has repeated our work yet.
- You cannot rerun the first four cases, because their code and test data are not public. You can recount Case 0006 from GitHub’s public files.
- No result here is a certification, or a promise that a system is safe.

## Five open studies, January 2027

Each plan was written and locked before the main run. The plans, code and test data are public, so anyone can run them again. Code repeats them every month, with no AI, and posts the numbers whether they are good or bad. A second agent in our lab rebuilt part of E22. The other four have had no separate rebuild.

| Study | Question | What we measured | Keep in mind |
| --- | --- | --- | --- |
| E20 | Can an order hidden in an email take over a small AI model? | With no protection, five models wrote to the attacker in 39% and 44% of two sets of 80 attacks. A one-line warning did not clearly help. | Small models and fixed attacks only. On one model the warning made things worse. |
| E21 | Can true messages poison a fraud filter? | 80 true, correctly labelled messages made it miss 52% to 98% of real reports about one shop, up from 18% to 31%. Overall accuracy barely moved. | The shops are made up. None of our five fixes was clean. A third, slower filter was still running when this was written. |
| E22 | Can an owner prove that someone copied a model? | Our simple version of a known proof accused 380 of 400 honest rivals that had learned from half of the same public records, and 14 of 400 that had not. | These are our loan screens, not a lender’s. Other kinds of proof may do better. |
| E23 | Do popular downloadable models change under the same name? | In 2026, 1.2% of months brought a change to a popular text model. Of new models, 39% changed in their first week. Only 2.6% of pages name a fixed version. | A change is not a fault. We read the files and did not run the models. |
| E27 | Can a screen show a real wallet operation in plain words? | With published standards alone, 29% of 3,036 operations on Base and 60% of 1,717 on Ethereum. | Our own Case 0005 checker would read only 0.9% and 6.5%. That is ours to fix. |

**Study E20: attacks in which the hidden order was obeyed, first set**

- No protection: 39%
- One-line warning: 38.2%
- Long warning: 22.2%
- Outside text marked: 12.5%
- Each message read alone, with no way to send: 0%

Reading each message alone stops the sending by design. The attacker’s address still appeared in about 70% of those answers, where a person could believe it.

## How our research is different

A 2026 review looked at 198 papers that tested a defense for language models. Most used only fixed attacks: 63% of the most cited papers, 68% of a random sample from arXiv and 96% of a sample found only in the Scopus index. An attack built to beat that one defense appeared in 16%, 11% and 0%.[1] Our own study of tricks in text, E20, also used only fixed attacks, so it shares that weakness.

### 1. We assume part of the system is already taken over

Our rule is to name what the attacker already controls, on a scale from nothing (C0) to an insider (C7), and ask what still holds. The rule is recent. Only Case 0006 and study E22 name their step so far, and Case 0006 looked at ordinary changes, not an attack.

### 2. We attack our own fixes and publish what gets through

Four of our five cases test a protection we built, and all four list a way past it or a limit that we found later. In Case 0005, our first fix passed our own 53 attacks. Two AI reviewers in our lab then broke it in seven ways. The findings page describes them. All seven are fixed.

### 3. We test accidents as well as attacks

Case 0001 is about crashes and faults, and Case 0006 is about ordinary software updates. A November 2026 study shows why that matters: of 72 AI agent incidents that did real harm, 62 had no attacker.[2]

### 4. We compare a tool’s whole definition, including its safety labels

A tool can carry labels such as “read-only” or “destructive”, and an app may use them to decide what runs without asking. In Case 0006, 140 of the 441 changes touched only the section that holds those labels. A fingerprint of the name, description and inputs missed every one of them. Two larger studies of changing tools do not report changes to those labels.[3][4]

### 5. Our journal makes forecasts before the facts arrive

Code writes each note, and no AI model runs when it does. It posts some forecasts before the data exists, then scores each one beside the simplest possible guess. Every note and forecast goes into a log where each line carries a fingerprint of the line before, so anyone who kept a copy can spot a later change. The first forecasts were posted on 1 January 2027. None had been scored when this was written.

### 6. What is still open sits beside the result

Each case lists the holes we did not close, and our mistakes stay in the record. In Case 0006, a second AI agent in our lab recounted everything without our code. One of our counts was wrong. We adopted the correction, and the page says so.

## Where others do the same, or are ahead

| Work | What they did | How we compare |
| --- | --- | --- |
| NIST and the UK AI Security Institute | More than 400 people made over 250,000 attack attempts on 13 AI models. At least one worked on every model.[5] An earlier contest drew 1.8 million attacks on 22 AI agents.[6] | Our two tests of AI models are small: three models in one, five in the other. |
| OWASP and MITRE | They keep shared lists of risks and attack methods. More than 100 experts worked on OWASP’s list for AI agents.[7] MITRE ATLAS describes 240 techniques and 85 case studies.[8] | Our journal follows ATLAS. We keep no list of our own. |
| Studies of changing tools | Of 8,900 servers with several versions, 51.1% changed what they advertise.[3] In 28.8% of 21,902 tool updates, the new version accepted something the approved one would have refused.[4] | Case 0006 covers one server. |
| Approve What, Exactly? | It ties an approval to the exact action, assumes the AI and its computer are taken over, uses formal proofs and reports what fails.[9] | This is the closest to how we work. We have no formal proofs. |
| Payment studies | One made 22 findings across seven payment systems for AI.[10] Another made 40 new ones in a formal study of four.[11] | We have tested only our own payment code. |
| CaMeL | It solves 77% of the tasks in a public test with security that can be proved, against 84% with no defense.[12] | None of our protections comes with a proof. |
| ROGUE-AI | It rebuilt reported AI incidents and reproduced the harm in 89% of 108 attempts. Anyone can run it.[2] | Anyone can run our open studies, but not our first four cases. |

## Check our work

- [Findings, with every open hole](https://towers.jqfreeman.com/findings.html)
- [Monthly tests](https://towers.jqfreeman.com/tests/)
- [How we measure](https://towers.jqfreeman.com/method.html)
- [The journal](https://towers.jqfreeman.com/journal/)
- [Copies for AI to read](https://towers.jqfreeman.com/llms.txt)
- [Tell us about an error](https://towers.jqfreeman.com/disclosure.html)

## Sources

1. Alotaibi et al., audit of papers that test a defense for language models, November 2026. https://arxiv.org/html/2612.00254v1
2. Wang et al., ROGUE-AI, November 2026. https://arxiv.org/html/2611.26553v2
3. Kraishan, census of 21,643 tool servers, September 2026. https://arxiv.org/html/2609.14119
4. Luo et al., The Name Is Not the Tool, December 2026. https://arxiv.org/html/2612.25397
5. NIST, large-scale red-teaming competition, March 2026. https://www.nist.gov/blogs/caissi-research-blog/insights-ai-agent-security-large-scale-red-teaming-competition
6. UK AI Security Institute, public competition, July 2025. https://www.aisi.gov.uk/research/security-challenges-in-ai-agent-deployment-insights-from-a-large-scale-public-competition
7. OWASP Top 10 for Agentic Applications, December 2025. https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
8. MITRE ATLAS, version 2026.12. https://atlas.mitre.org/
9. Kodathala et al., Approve What, Exactly?, October 2026. https://arxiv.org/pdf/2610.21063
10. Huang et al., RelPay, December 2026. https://arxiv.org/html/2612.20927v1
11. Jiang et al., A Formal Analysis of Agent Payment Protocols, August 2026. https://arxiv.org/pdf/2609.00060
12. Debenedetti et al., CaMeL, June 2025. https://arxiv.org/abs/2503.18813

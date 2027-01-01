AI Security 

# Find the failure. Prove it safely. Fix it in code. 

Richmond Towers looks for the ways AI systems can be broken, tricked or misused. That includes AI that handles money, and everything else AI is trusted with. We test on our own code and on public data, report exact counts, and say what is still broken. 

Read Security Findings About Us (PDF) 

RICHMOND TOWERS 

Posture Defense only 

Data Synthetic, public 

Scripts No scripts on this site 

Scope Local and public-data results, not production guarantees 

Scope & Limits 

## Local results, not production guarantees 

Every study here tests predicted AI failures on our own code using synthetic data, or measures them on public data. None touches live accounts or tests outside systems. Our checks are not fully independent: some shared an underlying model family, and every check on the cases ran on one machine. 

New in January 2027 

## Five open studies that anyone can rerun 

Tricking a model with text, poisoned training data, stolen models, models that change under the same name, and real wallet operations. Code repeats them every month and posts the numbers, good or bad. 

39% and 44% 

Study E20 · Tricked by text 

How often five small AI models obeyed an order hidden in an email, in two sets of 80 attacks. A one-line warning did not clearly help. Reading each message alone, with no way to send, stopped it. 

80 messages 

Study E21 · Poisoned training data 

True and correctly labelled, and enough to make a fraud filter miss 52% to 98% of real reports about one shop, up from 18% to 31% . The shops are made up; the questions are public. 

380 / 400 

Study E22 · Stolen models 

Honest rivals that a proof of copying accused, because they had learned from half of the same public records. Of rivals trained on other people’s records it accused 14 / 400 . 

Bounded Lab Measurements 

## Findings on synthetic fixtures and public data 

Every number below comes from recorded local experiments on our own software. None is a production guarantee or a live financial test. 

0 / 204 

Case 0001 · Fault Fail-Open 

Transition/fault pairs producing a spending grant after local state-persistence hardening on a tested revision, down from 38 / 204 in the baseline (the 204 pairs include controls and deliberate exits). Three rollback limits remain open. 

0 / 8 

Case 0002 · Self-Certification 

Defective packets accepted when pairing the publication gate with a separate evidence checker that knew the defect categories, down from 7 / 8 on the paper-only gate alone ( 4 / 4 complete packets passed). Follow-up tests later found the checker accepted 2 records with repeated JSON keys. 

600 / 600 

Case 0003 · Tool Change 

Declared tool changes stopped by normalized field pinning in one study. In a separate destination-rule study, 0 / 200 unapproved routed sends were delivered and 500 / 500 legitimate sends passed, while repeats and changed payloads to permitted destinations still delivered ( 100 / 100 each) and a same-process probe bypassed both checks ( 1 unapproved delivery per mode). 

Honest Limits 

## What these measurements do and do not show 

What we publish 

- Security findings, including leaks, holes, and gaps in our own designs and in public specifications. 

- Exact measured counts on synthetic data, paired with what each change did not solve. 

- Null results and observed bypasses alongside positive findings. 

Honest limits 

- Local synthetic results, not production guarantees. Each count applies only to the tested code revision, fixtures, and stated exceptions. 

- Checks are not fully independent: some shared an underlying model family and all ran on one machine. 

- No real wallets, brokers, production keys, or live external systems were touched; a local lab test is not certification or a guarantee against loss. 

Explore 

## More to read 

About Richmond Towers What we look at, what we have found, and how our research differs from other AI security work. Five pages. Read the PDF → Security Findings Five cases and five open studies, with counts, observed gaps, and open limits. Read findings → El Gallo Papers Research records prepared for El Gallo, our research paper, with counts and limits. Read papers → Journal Short notes written by code when public security records change, and what to do about each one if you build or run AI. Read the journal → Monthly Tests Five studies that repeat on the 2nd of each month. Code runs them and posts the numbers. No AI takes part. See the numbers → Open Lab The plans, code and test data behind the open studies, for anyone who wants to check or repeat them. Open on GitHub →

AI Agent Security 

# Find the failure. Prove it safely. Fix it in code. 

Richmond Towers tests predicted AI agent failure modes on our own code using synthetic local data and, where possible, public real-world data. We report exact counts and state what remains unfixed. 

Read Security Findings View El Gallo Papers 

RICHMOND TOWERS 

Posture Defense only 

Data Synthetic local 

Scripts No scripts on this site 

Scope Local and public-data results, not production guarantees 

Scope & Limits 

## Local results, not production guarantees 

Every study here tests predicted AI agent failures on our own code using synthetic data, or measures them on public data. None touches live accounts or tests outside systems. Our checks are not fully independent: some shared an underlying model family and all ran on one machine. 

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

## Findings, papers and journal 

Security Findings Cases 0001–0003, 0005 and 0006 with selected counts, observed gaps, and open limits. Read findings → El Gallo Papers Research records prepared for El Gallo, our research paper, with counts and limits. Read papers → Journal Short notes written by code when public security records change, and what each change means for an agent that handles money. Read the journal →

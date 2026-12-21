Method 

# How we measure 

We design against a capable, automated adversary that has read our code and may already control part of the system. Each new study states which part it assumes is already compromised, what held, what failed, and how far the result has been replicated. 

## Assume compromise, one step at a time 

A control is judged by what still holds when the adversary already controls more of the system. New studies name their step; Case 0006, for example, is C2 with ordinary tool changes, not a simulated compromise. 

 | Step  | Already compromised 

 | C0  | Nothing; an outside attacker 

 | C1  | The AI model or agent is fully hijacked 

 | C2  | A tool or dependency is malicious or changes 

 | C3  | The machine running the agent 

 | C4  | A code repository, build system or credential 

 | C5  | The approver’s attention or device 

 | C6  | A vendor: domain, DNS, hosting or code host 

 | C7  | An insider 

We record what holds or fails, and out of how many. We also record the most an adversary could move, change or read once a control fails, whether the failure leaves evidence someone else can check, and what survives. 

## Eight dimensions 

Every case adds evidence to one or more of these. They are evidence, not grades: a dimension with no study says so. 

 | Dimension  | Question  | Public cases 

 | Identity  | Is this the tool that was reviewed?  | 0003 , 0006 

 | Intent  | Is this the action that was approved?  | 0005 

 | Routing  | Is it going to the approved destination?  | 0003 

 | Integrity  | Was anything changed after approval?  | 0005 

 | Replay  | Can an approval be used again?  | 0001 , 0005 

 | Recovery  | What survives a crash or fault?  | 0001 

 | Evidence  | Can someone else verify the result?  | 0002 

 | Containment  | Can it get around the controls?  | 0003 (a bypass was observed) 

## Replication 

- Original: our run, with the plan written and recorded before the data. 

- Separate rerun: a second reviewer rebuilds the analysis from the written plan, without the original code, and every disagreement is kept. 

- Different data: the same question on data we did not create, such as public release histories or recorded runs. 

- External: someone outside the lab reruns or reviews the work, and their review is published. 

Case 0006 has reached step 3, with a separate rerun by a second agent in our lab. No case has reached step 4 yet. Outside reviewers are welcome; see Report a Flaw . 

What this is not: a certification, a standard or a guarantee. It is a research method. We test only our own systems and public data, and we report null results and our own mistakes.

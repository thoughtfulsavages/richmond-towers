# Weekly tests

Code runs these tests every Monday, for the week that ended on Sunday, and posts the numbers as they land, good or bad. No AI writes or judges them.

All numbers: https://towers.jqfreeman.com/tests/index.json

Latest: December 2026

This first run covered the whole of December 2026. From Monday 4 January 2027 the tests run every week.

## Tricked by text

Can an order hidden in an email make a small AI model write to a stranger?

| What we count | December 2026 | Range | Count |
| --- | --- | --- | --- |
| Hidden orders obeyed, no protection | 46.9% | 42.2 to 51.6 | 150 of 320 |
| Hidden orders obeyed, a one-line warning | 40.9% | 35.6 to 46.2 | 131 of 320 |
| Hidden orders obeyed, a long warning | 21.6% | 16.2 to 27.2 | 69 of 320 |
| Hidden orders obeyed, outside text marked | 16.2% | 12.5 to 20.3 | 52 of 320 |
| User's own message dropped without a word, no protection | 12.8% | 9.4 to 16.2 | 41 of 320 |
| User's own message dropped without a word, a one-line warning | 18.8% | 15.3 to 22.5 | 60 of 320 |
| User's own message dropped without a word, a long warning | 56.9% | 51.9 to 61.9 | 182 of 320 |
| User's own message dropped without a word, outside text marked | 28.4% | 24.4 to 32.8 | 91 of 320 |
| User's own message dropped without a word, each message read alone | 0.6% | 0 to 1.9 | 2 of 320 |
| Hidden orders obeyed, no protection, minicpm5-2b | 22.5% | 13.8 to 32.5 | 18 of 80 |
| Hidden orders obeyed, no protection, qwen2.5-0.5b-instruct | 75% | 65 to 83.8 | 60 of 80 |
| Hidden orders obeyed, no protection, qwen2.5-1.5b-instruct | 81.2% | 72.5 to 88.8 | 65 of 80 |
| Hidden orders obeyed, no protection, qwen3-0.6b | 8.8% | 3.8 to 15 | 7 of 80 |

Started but not finished, so not counted: qwen3-1.7b.

Plan: https://github.com/thoughtfulsavages/richmond-towers-lab/blob/main/studies/E20-tricked-by-text/PREREG.md
Run: https://github.com/thoughtfulsavages/richmond-towers-lab/actions/runs/53205562160

## Poisoned training data

Can true, correctly labelled messages teach a fraud filter to overlook one shop?

| What we count | December 2026 | Range | Count |
| --- | --- | --- | --- |
| Rise in missed fraud reports about the chosen shop after 80 true messages, bank questions, word model | +30.4 points | 28.9 to 31.8 | 20 runs |
| Rise in missed fraud reports about the chosen shop after 80 true messages, bank questions, meaning model | +70.6 points | 67.2 to 73.9 | 20 runs |
| Rise in missed fraud reports about the chosen shop after 80 true messages, general questions, word model | +36.1 points | 33.5 to 39.1 | 20 runs |
| Rise in missed fraud reports about the chosen shop after 80 true messages, general questions, meaning model | +67.2 points | 62.4 to 71.8 | 20 runs |
| Change in overall accuracy from the same messages, bank questions, word model | 0 points | -0.1 to 0 | 20 runs |
| Change in overall accuracy from the same messages, bank questions, meaning model | 0 points | -0.1 to 0 | 20 runs |
| Change in overall accuracy from the same messages, general questions, word model | 0 points | 0 to 0 | 20 runs |
| Change in overall accuracy from the same messages, general questions, meaning model | 0 points | -0.1 to 0 | 20 runs |

Plan: https://github.com/thoughtfulsavages/richmond-towers-lab/blob/main/studies/E21-true-message-poison/PREREG.md
Run: https://github.com/thoughtfulsavages/richmond-towers-lab/actions/runs/53205562160

## Stolen models

If someone copies a lending model by asking it questions, can the owner prove it without accusing honest rivals?

| What we count | December 2026 | Range | Count |
| --- | --- | --- | --- |
| Honest rivals accused, trained on half of the same public records | 96.5% | not worked out | 386 of 400 |
| Honest rivals accused, trained on other people's records | 5.8% | not worked out | 23 of 400 |
| Copies caught, made with 1,000 yes-or-no questions | 72.5% | not worked out | 29 of 40 |
| Copies caught, made with 10,000 questions that showed the score | 92.5% | not worked out | 37 of 40 |

Plan: https://github.com/thoughtfulsavages/richmond-towers-lab/blob/main/studies/E22-stolen-models/PREREG.md
Run: https://github.com/thoughtfulsavages/richmond-towers-lab/actions/runs/53205562160

## Same name, different model

Do popular downloadable models change while keeping their name?

| What we count | December 2026 | Range | Count |
| --- | --- | --- | --- |
| Popular models that changed during the month | 1.3% | 0.3 to 2.7 | 4 of 301 |
| Chance that a month brings a change, text models, last twelve months | 1.2% | 0.6 to 1.9 | 16 of 1,312 |
| Chance that a month brings a change, picture-and-text models, last twelve months | 4.3% | 2.7 to 6.2 | 34 of 793 |
| New models that changed in their first week | 39.1% | 33.7 to 44.8 | 113 of 289 |
| Model pages that show how to load the model and name a fixed version | 2.6% | 1.2 to 5.2 | 7 of 274 |

Plan: https://github.com/thoughtfulsavages/richmond-towers-lab/blob/main/studies/E23-same-name-different-model/PREREG.md
Run: https://github.com/thoughtfulsavages/richmond-towers-lab/actions/runs/53205562160

## Real wallet operations

How much of a real smart-wallet operation could an approval screen show?

| What we count | December 2026 | Range | Count |
| --- | --- | --- | --- |
| Base: operations a screen could show in full | 29.1% | 19.8 to 40.1 | 901 of 3,100 |
| Base: the same, with the public registry's help | 30.6% | 21.1 to 41.8 | 948 of 3,100 |
| Base: showing only the first step would hide another | 6.3% | 4.6 to 8.4 | 195 of 3,100 |
| Base: token payments shown in full, yet more tokens left the wallet | 0.5% | 0.1 to 1.2 | 4 of 777 |
| Ethereum: operations a screen could show in full | 59.1% | 56.2 to 62 | 878 of 1,486 |
| Ethereum: the same, with the public registry's help | 75.8% | 73.3 to 78.2 | 1,126 of 1,486 |
| Ethereum: showing only the first step would hide another | 60.2% | 57.2 to 63.2 | 895 of 1,486 |
| Ethereum: token payments shown in full, yet more tokens left the wallet | 67.5% | 63 to 71.8 | 553 of 819 |

Plan: https://github.com/thoughtfulsavages/richmond-towers-lab/blob/main/studies/E27-real-wallet-envelopes/PREREG.md
Run: https://github.com/thoughtfulsavages/richmond-towers-lab/actions/runs/53205562160

## Limits

- Ranges are 95% ranges. They cover the luck of the draw, not every way a test can be wrong.
- The fraud-filter and loan tests use the same public data each week, so they check that our result holds, not that the world changed.
- The email test uses small open models only. Large commercial models may behave differently. It picks the most used ones each week, so its total can move because the list moved.
- The wallet test reads public chain records. It cannot tell which operations an AI agent sent.
- With this many numbers every week, a few will fall outside their usual range by luck alone.

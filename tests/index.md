# Monthly tests

Code runs these tests on the 2nd of each month and posts the numbers as they land, good or bad. No AI writes or judges them.

All numbers: https://towers.jqfreeman.com/tests/index.json

## Limits

- Ranges are 95% ranges. They cover the luck of the draw, not every way a test can be wrong.
- The fraud-filter and loan tests use the same public data each month, so they check that our result holds, not that the world changed.
- The email test uses small open models only. Large commercial models may behave differently.
- The wallet test reads public chain records. It cannot tell which operations an AI agent sent.

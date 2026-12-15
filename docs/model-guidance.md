# How to assign tasks to different models

Start with the same set of skills for GPT-6.3 Astra, GPT-6.2 Sol and GPT-6.1
Terra. Adjust the level of detail in the prompt to the consequences of an
error. In the [three-model comparison](pilot-2026-12-15.md), which used the
Polish skills, a common migration test detected a loss of precision in
solutions from two models.

## What to include in a task

Describe the expected outcome and any constraints the agent cannot infer
from the code. If you know of an important failure case, describe what the
user should see and which data should remain intact. Let the agent choose
the solution within the project's agreed constraints. For a typo, just
identify the text and its location.

| Example prompt | What to check in the result |
| --- | --- |
| Add a required field to the form. Imports must still be able to update just the name. | Does the API distinguish an omitted field from an empty value and preserve the original record after rejection? |
| Fix the message for duplicate entries. Preserve the API contract. | Does the same test expose the bug before the fix and pass afterward? Is there still just one entry? |
| Fill in missing categories on a copy of the data. Preserve other values and handle retries. | Did the comparison also cover records that already had a category and fields at risk of losing precision? |
| Create a local notes app. Keep the list across restarts. Reject empty entries. | Can you run the app from the supplied files and read earlier entries after an error? |

## Choosing a model for your project

- Keep your current model if it meets the criteria. In the pilot, all three
  handled shared validation, refactoring and a conflict between a form and
  an API, among other tasks.
- In this sample, Astra had the shortest total time and used the fewest
  tokens. Sol preserved data precision in both trials even before the
  instructions changed. Terra did so in both trials after the clarification.
  Use these observations to guide your own project trials. Choosing a model
  for visual work requires a separate browser comparison.
- If time or cost matters, repeat representative tasks on your stack using
  comparable tools. Among correct solutions, compare time to acceptance,
  necessary corrections and resource use. A total token count that includes
  cached input is insufficient to calculate the price.
- When models fail on the same case, check the project contract, test data
  and shared instructions. Consider a separate variant only after observing
  a repeatable difference and checking that the variant improves the outcome
  without causing regressions in other tasks.

[How to repeat the comparison](../evals/README.md#comparing-models)

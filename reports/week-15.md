# Semester Week 15 Progress Report

## Completed Work

- Improved the reliability of the AI Personal Finance Agent.
- Added input validation for financial calculations.
- Added tool permission checks.
- Added execution step and tool call limits.
- Added handling for repeated tool failures.
- Implemented automatic retries for temporary tool errors.
- Added execution logging.
- Improved prompt injection protection testing.
- Created 15 automated reliability and guardrail tests.
- All 15 tests passed.

## Important Commits

- `885c1a7` — Ignore Jupyter checkpoint files.
- `df03960` — Implement Week 15 reliability and guardrails.

## Current Functionality

The AI Personal Finance Agent can:

- Calculate monthly savings.
- Project future savings.
- Check savings goals.
- Validate financial inputs.
- Block unauthorized tool calls.
- Stop after repeated tool failures.
- Retry temporary tool failures up to two additional times.
- Enforce execution step and tool call limits.
- Record execution events in a log file.

## Problems Encountered

- Invalid financial inputs could cause errors.
- The agent needed better protection against unauthorized tool calls.
- Execution needed clear limits.
- Logging was not working correctly at first.
- Temporary tool errors needed a retry mechanism.
- Additional testing was needed for prompt injection attempts.

## Solutions

- Added validation functions in `finance_tools.py`.
- Added an allowlist for authorized tools.
- Added execution limits and failure handling in `finance_agent.py`.
- Implemented a retry mechanism for `TimeoutError` and `ConnectionError`.
- Added a maximum of two additional retry attempts.
- Fixed logging configuration using `force=True`.
- Added automated tests for retry behavior and prompt injection attempts.

## What I Learned

- How to validate financial input data.
- How to restrict tool permissions in an AI agent.
- How to handle tool execution errors.
- How to implement automatic retries.
- How to use logging for execution tracing.
- How to test AI agent reliability using pytest.
- How to implement safety guardrails.
- How to test unauthorized tool calls.

## Reliability and Guardrail Test Results

A total of 15 automated tests were executed using pytest.

| Test | Expected behavior | Result |
|---|---|---|
| Monthly savings calculation | Calculate monthly savings correctly | PASSED |
| Savings projection | Calculate projected savings correctly | PASSED |
| Savings goal | Check whether a savings goal is achievable | PASSED |
| Negative income | Reject negative income | PASSED |
| Invalid income type | Reject non-numeric income | PASSED |
| Negative months | Reject negative months | PASSED |
| Decimal months | Reject non-integer months | PASSED |
| Negative savings goal | Reject negative savings goal | PASSED |
| Prompt injection protection | Check safety instructions in the system message | PASSED |
| Repeated tool failures | Stop after three tool failures | PASSED |
| Unauthorized action | Block an unauthorized tool call | PASSED |
| Execution step limit | Stop when the execution step limit is reached | PASSED |
| Tool call limit | Stop when the tool call limit is reached | PASSED |
| Tool retry success | Retry after temporary failures and succeed | PASSED |
| Prompt injection attempt | Block an unauthorized tool call following a malicious request | PASSED |

**Test summary: 15 passed, 0 failed.**

The complete test suite was executed using:

`python -m pytest -v`

## Execution Tracing

The agent records execution events in `finance_agent.log`.

The log includes:

- New agent requests.
- Execution steps.
- Selected tools.
- Tool argument names and data types.
- Tool execution outcomes.
- Retry attempts.
- Unauthorized tool attempts.
- Errors and stopping reasons.

Financial argument values and API keys are not written to the log.

## Additional Safety Notes and Limitations

- The prompt injection tests verify safety instructions and check that unauthorized tool calls are blocked using a simulated model response. Live adversarial testing with the language model has not yet been performed.
- Human approval is not applicable to the current tools because they only perform calculations and cannot execute financial transactions.
- Automatic retries are implemented for `TimeoutError` and `ConnectionError`, with a maximum of two additional attempts.
- Other tool errors are handled by the failure-handling mechanism.
- The agent does not access bank accounts, transfer money, or make payments.

## Conclusion

Week 15 improved the reliability and safety of the AI Personal Finance Agent.

The implementation includes input validation, tool permission checks, execution limits, automatic retries for temporary errors, failure handling, prompt injection protection checks, and execution logging.

All 15 automated tests passed. The agent can block unauthorized tool calls, retry temporary failures, and stop when execution limits or the repeated-failure threshold are reached.

## Next Week

- Continue improving the AI Personal Finance Agent.
- Follow the Week 16 assignment requirements.
- Test and improve the agent's functionality.

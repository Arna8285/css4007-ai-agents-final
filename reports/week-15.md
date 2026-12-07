# Semester Week 15 Progress Report

## Completed Work

- Improved the reliability of the AI Personal Finance Agent.
- Added input validation for financial calculations.
- Added tool permission checks.
- Added execution step and tool call limits.
- Added handling for repeated tool failures.
- Added execution logging.
- Created 13 automated reliability and guardrail tests.
- All 13 tests passed.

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
- Enforce execution step and tool call limits.
- Record execution events in a log file.

## Problems Encountered

- Invalid financial inputs could cause errors.
- The agent needed better protection against unauthorized tool calls.
- Execution needed clear limits.
- Logging was not working correctly at first.

## Solutions

- Added validation functions in `finance_tools.py`.
- Added an allowlist for authorized tools.
- Added execution limits and failure handling in `finance_agent.py`.
- Fixed logging configuration using `force=True`.
- Added automated tests to check reliability and safety.

## What I Learned

- How to validate financial input data.
- How to restrict tool permissions in an AI agent.
- How to handle tool execution errors.
- How to use logging for execution tracing.
- How to test AI agent reliability using pytest.
- How to implement safety guardrails.

## Reliability and Guardrail Test Results

A total of 13 automated tests were executed using pytest.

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
| Prompt injection protection | Check that safety instructions are present in the system message | PASSED |
| Repeated tool failures | Stop after three tool failures | PASSED |
| Unauthorized action | Block an unauthorized tool call | PASSED |
| Execution step limit | Stop when the execution step limit is reached | PASSED |
| Tool call limit | Stop when the tool call limit is reached | PASSED |

**Test summary: 13 passed, 0 failed.**

## Execution Tracing

The agent records execution events in `finance_agent.log`.

The log includes:

- New agent requests.
- Execution steps.
- Selected tools.
- Tool argument names and data types.
- Tool execution outcomes.
- Unauthorized tool attempts.
- Errors and stopping reasons.

Financial argument values and API keys are not written to the log.

## Additional Safety Notes and Limitations

- The prompt injection test checks the presence of safety instructions in the system message. Live adversarial testing with the language model has not yet been performed.
- Human approval is not applicable to the current tools because they only perform calculations and cannot execute financial transactions.
- Automatic retries are not implemented. The agent stops after repeated tool failures.
- The agent does not access bank accounts, transfer money, or make payments.

## Conclusion

Week 15 improved the reliability and safety of the AI Personal Finance Agent.

The implementation includes input validation, tool permission checks, execution limits, failure handling, and execution logging.

All 13 automated tests passed. The agent can block unauthorized tool calls and stop when execution limits or the repeated-failure threshold are reached.

## Next Week

- Continue improving the AI Personal Finance Agent.
- Follow the Week 16 assignment requirements.
- Test and improve the agent's functionality.

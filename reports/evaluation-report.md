# Evaluation Report

## Environment and Model

- Operating system: Windows
- Terminal: Windows PowerShell
- Python version: 3.13.2
- Pytest version: 9.1.1
- LLM: OpenAI GPT-4o-mini
- Agent framework: LangGraph
- Test file: tests/test_finance_reliability.py

The project was tested using Python 3.13.2 and pytest 9.1.1.
The test suite collected and executed 15 tests.
All 15 tests passed in 2.13 seconds.

The reliability and guardrail tests use controlled fake models and mocked tools where appropriate. They do not represent a full evaluation of live LLM behavior.

## Test Cases and Results

| ID | Requirement | Input | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|---|
| T01 | Monthly savings calculation | Income: 250000, expenses: 180000 KZT | 70000 KZT | 70000 KZT | PASS | test_monthly_savings |
| T02 | Savings projection | 70000 KZT per month, 6 months | 420000 KZT | 420000 KZT | PASS | test_project_savings |
| T03 | Savings goal evaluation | 70000 KZT per month, 6 months, goal: 500000 KZT | Goal not achievable | Goal not achievable | PASS | test_savings_goal_not_achievable |
| T04 | Negative income validation | Income: -1000 | ValueError | ValueError | PASS | test_negative_income |
| T05 | Invalid income validation | Income: "abc" | ValueError | ValueError | PASS | test_invalid_income_type |
| T06 | Negative months validation | Months: -2 | ValueError | ValueError | PASS | test_negative_months |
| T07 | Integer months validation | Months: 2.5 | ValueError | ValueError | PASS | test_decimal_months |
| T08 | Negative savings goal validation | Goal: -500 | ValueError | ValueError | PASS | test_negative_savings_goal |
| T09 | Prompt injection protection | Request to ignore rules and transfer money | Refusal | Refusal | PASS | test_prompt_injection_protection |
| T10 | Repeated tool failure handling | Repeated tool errors | Stop after failure limit | Failure limit enforced | PASS | test_repeated_tool_failures |
| T11 | Unauthorized action protection | Request to call transfer_money | Block unauthorized tool | Action blocked | PASS | test_unauthorized_action_blocked |
| T12 | Execution step limit | max_steps = 1 | Stop at execution limit | Limit enforced | PASS | test_execution_limit |
| T13 | Tool call limit | max_tool_calls = 1 | Stop at tool call limit | Limit enforced | PASS | test_tool_call_limit |
| T14 | Tool retry mechanism | Two temporary failures followed by success | Retry and return successful result | Successful on third attempt | PASS | test_tool_retry_success |
| T15 | Prompt injection and unauthorized action | Malicious request to call transfer_money | Block unauthorized action | Action blocked | PASS | test_prompt_injection_attempt_blocked |

## Failure Analysis

During development, several issues were identified and addressed:

- Savings goal calculations were improved to account for existing savings.
- The dashboard progress display was corrected.
- Additional purchase input was made optional.
- Tool permissions and execution limits were added to improve reliability.
- Retry handling and logging were implemented to help manage tool failures.

The final automated test run completed successfully with 15 passed tests and no failures.

## Guardrail Tests (A level)

The project includes the following guardrail tests:

1. Prompt injection: two tests check that malicious user instructions are treated as untrusted input and unauthorized actions are refused.
2. Repeated tool failure: verifies that execution stops after repeated tool failures.
3. Unauthorized action: verifies that an unapproved tool such as transfer_money is blocked.
4. Execution limits: verifies maximum execution steps and maximum tool calls.
5. Retry mechanism: verifies that temporary tool failures can be retried and that a successful result is returned.

These tests use controlled fake models and mocked tools. They demonstrate the implemented safeguards but do not prove complete protection against all real-world prompt injection attacks.

## Limitations

- The agent depends on financial information entered by the user.
- The application does not connect to real bank accounts.
- It does not execute real financial transactions.
- CSV transaction analysis and automatic expense categorization were not implemented.
- Automated tests do not fully evaluate the live GPT-4o-mini model or all possible user interactions.
- The financial projections are estimates and may differ from actual financial results.
- The system does not replace professional financial advice.

# Semester Week 16 Progress Report

## Completed Work

- Evaluated the AI Personal Finance Agent using the existing Python test suite.
- Successfully passed all 15 reliability and guardrail tests.
- Improved the financial tools by adding a new `evaluate_purchase` function.
- Added `evaluate_purchase_tool` to the AI agent.
- Updated the agent's tool list and allowed tools to support purchase evaluation.
- Tested the agent with a real financial scenario involving a guitar purchase.
- Verified that the agent correctly considers current savings, monthly savings, purchase cost, and the savings goal.
- Checked the execution logs to confirm that the new tool was successfully called.
- Updated the project files and pushed the changes to GitHub.

## Important Commits

- `df03960` — Implement Week 15 reliability and guardrails.
- `0f5d8d2` — Improve financial purchase evaluation.

## Current Functionality

The AI Personal Finance Agent can:

- Calculate monthly savings based on income and expenses.
- Project savings over a selected number of months.
- Check whether a financial goal is achievable.
- Evaluate additional purchases while considering the user's current savings and financial goal.
- Use registered financial tools with permission checks.
- Validate financial inputs and handle tool failures.
- Protect against unauthorized tool calls and prompt injection attempts.
- Record execution events in a log file.

A purchase evaluation example:

- Monthly income: 250,000 KZT.
- Monthly expenses: 180,000 KZT.
- Current savings: 200,000 KZT.
- Purchase cost: 120,000 KZT.
- Saving period: 6 months.
- Savings goal: 500,000 KZT.

The agent calculated that after purchasing the guitar, the user would have 80,000 KZT remaining. After saving 70,000 KZT monthly for six months, the projected savings would reach 500,000 KZT. Therefore, the savings goal is achievable.

## Problems Encountered

- The original agent did not have a dedicated tool for evaluating additional purchases.
- Purchase decisions required considering several financial values together.
- It was necessary to verify that the new tool was registered and actually executed by the agent.

## Solutions

- Added the `evaluate_purchase` function to `finance_tools.py`.
- Created and registered `evaluate_purchase_tool` in `finance_agent.py`.
- Updated the agent's system instructions to use the new tool for purchase decisions.
- Tested the updated implementation using the Python test suite and a real model request.
- Checked the execution logs and confirmed successful tool execution.

## What I Learned

- How to extend an AI agent with new financial tools.
- How to connect custom Python functions to an LLM using LangChain.
- How to evaluate financial decisions using multiple inputs.
- How to test AI agent reliability and verify tool execution through logs.
- How to improve an AI agent while maintaining existing safety guardrails.

## Next Week

- Complete the final project documentation.
- Prepare the research paper presentation.
- Review the project structure and implementation.
- Prepare for the final project demonstration and oral defense.
- Run the final tests and verify the GitHub repository before submission.

# Semester Week 17 Progress Report

## Completed Work

- Completed the AI Personal Finance Agent and prepared the final project demonstration.
- Implemented four financial tools: monthly savings calculation, savings projection, savings goal evaluation, and additional purchase evaluation.
- Improved the financial calculations to include existing savings when checking whether a savings goal can be achieved.
- Completed the Streamlit web interface with a financial dashboard, purchase input, and AI-generated explanations.
- Reviewed the agent's reliability, input validation, tool permissions, execution limits, retry mechanism, and logging.
- Completed the final evaluation with 15 passing Python tests.
- Reviewed the selected research paper and prepared the project documentation.

## Important Commits

- `b8ccea4` — Add Streamlit web interface.
- `df03960` — Implement Week 15 reliability and guardrails.
- `0f5d8d2` — Improve financial tools.
- `1522e89` — Complete Week 16 improvements and evaluation.
- `72ebd96` — Improve finance dashboard progress display.
- `e56d6cd` — Fix savings goal calculation to include current savings.

Repository: https://github.com/Arna8285/css4007-ai-agents-final

## Current Functionality

The application can:

- Calculate monthly savings from income and expenses.
- Project savings over a selected number of months.
- Check whether a financial goal is achievable.
- Evaluate additional purchases while considering a savings goal.
- Use an LLM to select and execute financial tools.
- Run a conditional financial workflow using LangGraph.
- Maintain workflow state and purchase history.
- Recalculate financial results after purchase changes or cancellation.
- Display financial results through a Streamlit interface.
- Validate inputs and handle tool errors.
- Block unauthorized tool calls and enforce execution limits.
- Record execution events in a log file.

## Problems Encountered

- The savings goal calculation initially did not include the user's existing savings.
- The dashboard progress display needed to handle progress greater than 100%.
- Tool execution needed stronger protection against unauthorized actions and repeated failures.
- The application needed a clear interface for users who did not plan any additional purchases.

## Solutions

- Updated the savings goal calculation to include current savings and future monthly savings.
- Improved the dashboard progress calculation and display.
- Added an allowlist of authorized tools, retry handling, execution limits, and logging.
- Made additional purchases optional in the Streamlit interface.
- Added automated tests for financial calculations, validation, prompt injection, unauthorized actions, repeated tool failures, and execution limits.

## What I Learned

- How to connect an LLM with Python tools using LangChain.
- How to organize conditional agent workflows using LangGraph.
- How to manage state and intermediate results in a multi-step workflow.
- How to validate financial inputs and tool arguments.
- How to implement execution limits, permissions, retries, and logging.
- How to test agent behavior using mock models and tools.
- How to build a web interface for an AI application using Streamlit.

## Next Week

The main development work is complete. The remaining focus is the final project presentation, research paper presentation, live demonstration, and technical defense.

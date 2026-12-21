# Final Report

## Fork URL and Final Commit Hash

GitHub Repository: https://github.com/Arna8285/css4007-ai-agents-final

Branch: main

Latest verified commit before final report updates: 72ebd9655d706ec0648df764bad9259c817a50e6

## Demonstrated Level and Functionality

Demonstrated Level: A — AI Personal Finance Agent.

The project is an AI-powered personal finance assistant. It helps users calculate savings, plan financial goals, and evaluate additional purchases.

The application can:
- Calculate monthly savings.
- Project savings over a selected period.
- Check savings goals.
- Evaluate additional purchases.
- Calculate savings after a purchase.
- Manage purchase history.
- Cancel purchases and recalculate savings.
- Answer financial questions using natural language.

Users can also use the application without entering an additional purchase.

## Setup and Execution

Requirements:
- Python 3.13.
- OpenAI API key.
- Dependencies from requirements.txt.

Install dependencies:

py -3.13 -m pip install -r requirements.txt

Configure the API key in the root .env file.

Run the application:

py -3.13 -m streamlit run app.py

Run tests:

py -3.13 -m pytest -v

## Architecture and Decisions

The project combines an LLM, financial tools, LangGraph, and Streamlit.

Main components:
- app.py — Streamlit web interface.
- src/finance_agent.py — LLM agent and tool-calling logic.
- src/finance_tools.py — financial calculation functions.
- src/week14_workflow.ipynb — LangGraph workflow notebook.
- tests/ — automated tests.

The agent has four financial tools:
1. monthly_savings_tool.
2. project_savings_tool.
3. savings_goal_tool.
4. evaluate_purchase_tool.

The LLM selects appropriate tools according to the user's request.

LangGraph manages workflow state, conditional transitions, purchase history, cancellation, and recalculation.

Streamlit provides the user interface.

## Evaluation Results and Limitations

Automated test result: 15 passed.

Tests cover:
- Financial calculations.
- Input validation.
- Invalid and negative values.
- Unauthorized tool calls.
- Execution limits.
- Repeated tool failures.
- Retry behavior.
- Reliability and guardrails.

Limitations:
- Results depend on user-provided financial information.
- The application does not connect directly to bank accounts.
- It does not execute real financial transactions.
- Prompt-injection tests use controlled scenarios and are not exhaustive.
- The project is an educational prototype, not a professional financial advisory service.

## Tool Selection Evidence (C/A)

The agent uses an allowlist to restrict access to approved tools.

Available tools:
- monthly_savings_tool.
- project_savings_tool.
- savings_goal_tool.
- evaluate_purchase_tool.

Unauthorized operations, such as transferring money, are blocked.

Execution limits and input validation help prevent invalid or excessive tool calls.

## State, Multi-step Trace, and Guardrails (A)

The LangGraph workflow uses shared state to store financial information and intermediate results.

The state includes income, expenses, current savings, savings goal, target period, purchase information, purchase history, monthly savings, projected savings, workflow status, and response.

Example:

- Monthly income: 250,000 KZT.
- Monthly expenses: 180,000 KZT.
- Current savings: 200,000 KZT.
- Savings period: 6 months.
- Savings goal: 500,000 KZT.
- Guitar purchase: 120,000 KZT.

Monthly savings are 70,000 KZT.

After purchasing the guitar, current savings become 80,000 KZT.

After six months, projected savings become 500,000 KZT.

After cancelling the purchase, current savings return to 200,000 KZT and projected savings become 620,000 KZT.

Guardrails include input validation, tool permissions, execution limits, repeated-failure handling, logging, and conditional workflow transitions.

## Research Paper and Presentation (A)

Title: Graph-Based Agentic AI with LangGraph: Workflow Pathways for Long-Running Stateful Business Processes.

Authors: Daniel Pearson, Sidney Shapiro, Emiliano Sebastian Gonzalez Venegas, Sanad Al-Khatib, and Aurora Pinzón Arzola.

Original public release: 21 July 2026.

Paper: https://arxiv.org/abs/2607.19297

Local PDF: research/research-paper.pdf

The paper explains stateful and multi-step AI workflows using shared state, graph nodes, conditional routing, retries, interrupts, and checkpoints.

It is relevant to my project because the AI Personal Finance Agent uses LangGraph to manage financial state, purchase history, conditional transitions, and savings recalculation.

Selected figure: Figure 1.

The presentation will explain how workflow paths depend on the current state and decisions, connecting this idea to purchase evaluation, cancellation, and savings recalculation.

## AI Assistance Disclosure

AI assistance was used for explanations, debugging, code suggestions, documentation, and research summary preparation.

I reviewed and tested the implementation, adapted the code to the project requirements, and used automated tests to evaluate the application.

## Scope Changes and Final Implementation

The initial proposal included CSV transaction analysis and expense categorization. During development, the scope was refined to focus on a working AI Personal Finance Agent.

The final application focuses on savings calculations, financial goal projections, additional purchase evaluation, and stateful workflows.

CSV transaction analysis and category-based spending reports were not implemented. The application does not connect to bank accounts or execute real financial transactions.

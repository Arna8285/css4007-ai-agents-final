
@'
# Final Report

## Fork URL and Final Commit Hash

**GitHub Repository:** https://github.com/Arna8285/css4007-ai-agents-final

**Branch:** main

**Latest verified project commit before final report updates:** 72ebd9655d706ec0648df764bad9259c817a50e6

## Demonstrated Level and Functionality

**Demonstrated Level: A — AI Personal Finance Agent**

The project is an AI-powered personal finance assistant that helps users understand their savings and evaluate additional purchases.

The application can:
- Calculate monthly savings from income and expenses.
- Project savings over a selected period.
- Check whether a financial goal can be achieved.
- Evaluate an additional purchase.
- Calculate savings after a purchase.
- Manage purchase history and cancel purchases.
- Recalculate projected savings after changes.
- Answer financial questions using natural language.

The application also supports users who do not want to make an additional purchase.

## Setup and Execution

**Requirements:**
- Python 3.13
- An OpenAI API key
- Project dependencies listed in requirements.txt

**Setup:**

1. Clone the GitHub repository.
2. Open the project directory.
3. Install the dependencies:

`py -3.13 -m pip install -r requirements.txt`

4. Configure the OpenAI API key in the project's `.env` file.

**Run the application:**

`py -3.13 -m streamlit run app.py`

The Streamlit interface opens in the browser.

**Run automated tests:**

`py -3.13 -m pytest -v`

## Architecture and Decisions

The project combines an LLM, financial calculation tools, LangGraph, and a Streamlit interface.

**Main components:**

- `app.py` — provides the Streamlit web interface.
- `src/finance_agent.py` — implements the LLM agent and tool-calling logic.
- `src/finance_tools.py` — contains financial calculation and purchase evaluation functions.
- `src/week14_workflow.ipynb` — demonstrates the LangGraph workflow.
- `tests/` — contains automated tests.

**Financial tools:**

1. `monthly_savings_tool` — calculates monthly savings.
2. `project_savings_tool` — projects savings over time.
3. `savings_goal_tool` — checks whether a savings goal can be achieved, including current savings.
4. `evaluate_purchase_tool` — evaluates an additional purchase and its effect on savings.

The LLM uses tool calling to select appropriate financial operations.

LangGraph organizes stateful workflow operations, conditional transitions, purchase history, cancellation, and recalculation.

Streamlit provides a simple interface for entering financial information and viewing results.

## Evaluation Results and Limitations

The project was evaluated using automated tests.

**Test result: 15 passed.**

The tests cover:
- Financial calculations.
- Input validation.
- Invalid and negative values.
- Unauthorized tool calls.
- Execution step and tool call limits.
- Repeated tool failures.
- Retry behavior.
- Reliability and guardrails.

The project also includes logging to record important events and blocked operations.

**Limitations:**

- Financial results depend on the accuracy of user-provided information.
- The application provides estimates and does not connect directly to bank accounts.
- The agent does not execute real financial transactions.
- Prompt-injection testing uses controlled test scenarios and does not represent exhaustive security testing.
- The application is an educational prototype, not a professional financial advisory service.

## Tool Selection Evidence (C/A)

The project uses an allowlist to restrict the agent to approved financial tools.

The available tools are:
- `monthly_savings_tool`
- `project_savings_tool`
- `savings_goal_tool`
- `evaluate_purchase_tool`

The agent selects tools according to the user's request.

Unauthorized operations, such as transferring money, are blocked.

Execution limits and input validation help prevent invalid or excessive tool calls.

## State, Multi-step Trace, and Guardrails (A)

The LangGraph workflow uses shared state to store financial information and intermediate results.

The state includes:
- Monthly income and expenses.
- Current savings.
- Savings goal and target period.
- Purchase information and purchase history.
- Monthly savings and projected savings.
- Workflow status and response.

**Example scenario:**

A user has:
- Monthly income: 250,000 KZT.
- Monthly expenses: 180,000 KZT.
- Current savings: 200,000 KZT.
- Savings period: 6 months.
- Savings goal: 500,000 KZT.
- Additional purchase: Guitar for 120,000 KZT.

The agent calculates monthly savings of 70,000 KZT.

After purchasing the guitar, current savings become 80,000 KZT.

After six months, projected savings become 500,000 KZT.

If the purchase is cancelled, the workflow restores the previous savings amount and recalculates the projection to 620,000 KZT.

The project includes input validation, tool permissions, execution limits, repeated-failure handling, logging, and conditional workflow transitions.

## Research Paper and Presentation (A)

**Selected paper:**

Graph-Based Agentic AI with LangGraph: Workflow Pathways for Long-Running Stateful Business Processes.

**Authors:** Daniel Pearson, Sidney Shapiro, Emiliano Sebastian Gonzalez Venegas, Sanad Al-Khatib, and Aurora Pinzón Arzola.

**Original public release:** 21 July 2026.

**Paper link:** https://arxiv.org/abs/2607.19297

**Local PDF:** `research/research-paper.pdf`

The paper explains how LangGraph can support stateful and multi-step AI workflows through shared state, graph nodes, conditional routing, retries, interrupts, and checkpoints.

The paper is relevant to my project because the AI Personal Finance Agent uses LangGraph to manage financial state, purchase history, conditional transitions, and savings recalculation.

**Figure selected for presentation:** Figure 1.

I will explain how different workflow paths depend on the current state and decisions. I will connect this concept to purchase evaluation, cancellation, and savings recalculation in my project.

## AI Assistance Disclosure

AI assistance was used during project development for explanations, debugging, code suggestions, documentation, and preparation of the research summary.

I reviewed and tested the implementation, adapted the code to the project requirements, and used automated tests to evaluate the application.
'@ | Set-Content -Encoding utf8 .\reports\final-report.md

ChatGPT was used as an AI assistance tool during project development.

It helped with understanding concepts, debugging, code suggestions, testing guidance, and documentation.

The project code was reviewed, adapted, and tested during development. The final implementation and its functionality were checked by the student.

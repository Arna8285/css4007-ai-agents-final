# Final Project Report

## Fork URL and Final Commit Hash

**GitHub Repository:**  
https://github.com/Arna8285/css4007-ai-agents-final

**Final Commit Hash:**  
`72ebd9655d706ec0648df764bad9259c817a50e6`

**Project:** AI Personal Finance Agent  
**Demonstrated Level:** Level A

## Demonstrated Level and Functionality

The project implements an AI Personal Finance Agent that helps users understand their savings and evaluate additional purchases.

The application provides four financial tools:

1. `monthly_savings_tool` — calculates monthly savings from income and expenses.
2. `project_savings_tool` — projects savings over a selected number of months.
3. `savings_goal_tool` — checks whether a financial goal is achievable, including current savings.
4. `evaluate_purchase_tool` — evaluates an additional purchase and its effect on the savings goal.

The agent uses an LLM to select and call appropriate tools. The project also includes a Streamlit web interface where users can enter financial information and view results.

## Setup and Execution

**Requirements:**
- Python 3.13
- OpenAI API key
- Required Python libraries, including LangChain, LangGraph, Streamlit, and python-dotenv.

**Setup:**

1. Clone the repository:

```bash
git clone https://github.com/Arna8285/css4007-ai-agents-final.git
cd css4007-ai-agents-final
```

2. Install the required dependencies:

```bash
py -3.13 -m pip install streamlit langgraph langchain langchain-openai python-dotenv pytest
```

3. Create a `.env` file in the project root and add:

```text
OPENAI_API_KEY=your_api_key
```

4. Run the application:

```bash
py -3.13 -m streamlit run app.py
```

5. Open the local address:

`http://localhost:8501`

**Run tests:**

```bash
py -3.13 -m pytest -v
```

## Architecture and Decisions

The project uses Python, LangChain, LangGraph, OpenAI, and Streamlit.

The main architecture consists of:

- **Streamlit interface:** collects financial information and displays results.
- **LLM:** understands user requests and selects suitable financial tools.
- **Financial tools:** perform calculations and evaluate purchases.
- **Agent execution loop:** manages tool calls and controls execution.
- **LangGraph workflow:** manages financial state, conditional transitions, purchase history, and recalculation.

The agent uses `gpt-4o-mini` with temperature set to zero.

LangChain tool binding allows the LLM to select appropriate tools. An allowlist ensures that only authorized tools can be executed.

LangGraph is used for a separate stateful financial workflow with conditional routing.

## Evaluation Results and Limitations

The project was evaluated using an automated Python test suite.

**Test result: 15 tests passed.**

The tests cover:

- Monthly savings calculations.
- Savings projections.
- Savings goal evaluation.
- Invalid and negative financial inputs.
- Prompt injection protection.
- Unauthorized tool calls.
- Execution step and tool call limits.
- Repeated tool failures.
- Retry handling.

The application also records execution events using logging.

**Limitations:**

- The application provides calculations and recommendations, not professional financial advice.
- It does not connect to real bank accounts or perform financial transactions.
- The accuracy of LLM-generated explanations depends on the model, while financial calculations are handled by Python tools.
- Prompt injection tests use mock models and controlled test scenarios; they do not guarantee protection against every possible attack.

## Tool Selection Evidence (C/A)

The agent uses LangChain's `bind_tools()` functionality to make financial tools available to the LLM.

The LLM can select a tool based on the user's request. The agent then checks whether the requested tool is authorized before executing it.

The four available tools support monthly savings calculation, savings projection, savings goal evaluation, and purchase evaluation.

This demonstrates LLM-based tool selection and execution.

## State, Multi-step Trace, and Guardrails (A)

The project includes a stateful LangGraph workflow.

The workflow stores financial information, purchase history, intermediate calculations, and the final response. Conditional routing allows the workflow to respond differently depending on the user's action.

**Example multi-step scenario:**

Initial financial information:

- Monthly income: 250,000 KZT
- Monthly expenses: 180,000 KZT
- Current savings: 200,000 KZT
- Savings period: 6 months
- Savings goal: 500,000 KZT
- Additional purchase: Guitar costing 120,000 KZT

The workflow performs the following calculations:

1. Monthly savings: 250,000 - 180,000 = 70,000 KZT.
2. Savings after purchasing the guitar: 200,000 - 120,000 = 80,000 KZT.
3. Future savings over six months: 70,000 × 6 = 420,000 KZT.
4. Projected savings after the purchase: 80,000 + 420,000 = 500,000 KZT.

The user can also cancel the purchase. The workflow updates the purchase history and recalculates the results.

After cancelling the guitar purchase, projected savings become:

200,000 + (70,000 × 6) = 620,000 KZT.

This is 120,000 KZT above the savings goal.

**Implemented guardrails:**

- Input validation.
- Authorized tool allowlist.
- Protection against unauthorized tool calls.
- Maximum execution step and tool call limits.
- Retry handling for temporary tool failures.
- Stopping execution after repeated failures.
- Prompt injection protection instructions.
- Logging of execution events.

These features were tested using the automated test suite.

## Research Paper and Presentation (A)

**Selected research paper:**

*From Static Templates to Dynamic Runtime Graphs: A Survey of Workflow Optimization for LLM Agents.*

Authors: Ling Yue, Kushal Raj Bhandari, Ching-Yun Ko, Dhaval C Patel, Shuxin Lin, Nianjun Zhou, Jianxi Gao, Pin-Yu Chen, and Shaowu Pan.

Published in Findings of ACL: EMNLP 2026.

Official paper:  
https://aclanthology.org/2026.findings-emnlp.1393/

The paper discusses Agentic Computation Graphs and explains how LLM agent workflows can combine model calls, retrieval, tools, code execution, memory, and verification.

It compares static workflows, which are defined before execution, with dynamic workflows, which can change depending on the task.

This research is relevant to the project because the AI Personal Finance Agent uses a structured workflow with conditional routing and tool execution.

The project uses a predefined LangGraph workflow whose transitions depend on the current state and user action.

The research paper was reviewed and summarized in `research/research-summary.md`. The paper will be discussed during the final project presentation.

## AI Assistance Disclosure

ChatGPT was used as an AI assistance tool during project development.

It helped with understanding concepts, debugging, code suggestions, testing guidance, and documentation.

The project code was reviewed, adapted, and tested during development. The final implementation and its functionality were checked by the student.

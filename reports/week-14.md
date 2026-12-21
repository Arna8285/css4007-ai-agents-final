# Semester Week 14 Progress Report

## Completed Work

- Developed an AI Personal Finance Agent workflow using LangGraph.
- Implemented financial data validation.
- Added conditional routing for purchase and cancellation actions.
- Implemented purchase analysis and financial decision-making.
- Added purchase history management.
- Implemented purchase cancellation.
- Added automatic recalculation of savings after cancellation.
- Integrated InMemorySaver to preserve workflow state between calls within the same thread.
- Tested the main workflow, including successful purchases, unaffordable purchases, cancellations, invalid actions, and repeated cancellations.

## Important Commits

- `356f2fe` — Implement Week 14 LangGraph workflow.
- `aa4c46d` — Add research paper and research summary.

## Current Functionality

- Validates user financial information.
- Analyzes whether a planned purchase is affordable.
- Calculates remaining savings and projected savings.
- Checks whether a purchase affects the user's savings goal.
- Saves approved purchases in purchase history.
- Cancels existing purchases.
- Detects purchases that are not found in history.
- Recalculates savings after cancellation.
- Preserves workflow state between calls using InMemorySaver.

## Problems Encountered

- Purchases were initially added to history before the affordability decision.
- The cancellation process did not provide a clear response when a purchase was not found.
- The workflow needed to be recompiled after updating its nodes.

## Solutions

- Added conditional routing so purchase history is updated only after the financial decision.
- Improved cancellation logic to check purchase history and return appropriate status messages.
- Updated the cancellation node and recompiled the LangGraph workflow.
- Tested both successful and unsuccessful cancellation scenarios.

## What I Learned

- How to build a multi-step workflow using LangGraph.
- How to use conditional edges for decision-making.
- How to manage financial information through shared state.
- How to implement purchase history and cancellation logic.
- How to use InMemorySaver for thread-level state persistence.
- How to test different workflow scenarios.

## Next Week

- Improve the agent's conversational abilities.
- Connect natural-language user requests to workflow actions.
- Explore more advanced memory management.
- Improve the interaction between the LLM and the LangGraph workflow.

## Research Paper

- **Title:** Graph-Based Agentic AI with LangGraph: Workflow Pathways for Long-Running Stateful Business Processes.
- **Authors:** Daniel Pearson, Sidney Shapiro, Emiliano Sebastian Gonzalez Venegas, Sanad Al-Khatib, and Aurora Pinzón Arzola.
- **Original public release:** 21 July 2026.
- **Link:** https://arxiv.org/abs/2607.19297

The paper explains how LangGraph supports stateful and multi-step AI agent workflows through shared state, graph nodes, conditional routing, retries, interrupts, and checkpoints.

This research is relevant to my project because my AI Personal Finance Agent uses LangGraph to manage financial information, purchase history, conditional transitions, purchase cancellation, and savings recalculation.

I selected Figure 1 to explain how different workflow paths depend on the current state and decisions.

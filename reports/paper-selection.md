# Research Paper Selection — Semester Week 14 (A Level)

## Title

Graph-Based Agentic AI with LangGraph: Workflow Pathways for Long-Running Stateful Business Processes

## Authors

Daniel Pearson, Sidney Shapiro, Emiliano Sebastian Gonzalez Venegas, Sanad Al-Khatib, and Aurora Pinzón Arzola.

## Original Public Release Date

21 July 2026 (first public release on arXiv).

## Paper Link

https://arxiv.org/abs/2607.19297

## Relevance and Technical Contribution

This paper explains how LangGraph can be used to build stateful and multi-step AI agent workflows.

It describes important technical concepts such as typed shared state, graph nodes, conditional routing, deterministic tools, retries, checkpoints, and workflow recovery.

The paper presents three practical workflow examples:

1. SQL analytics with error correction and retry loops.
2. Agentic retrieval-augmented generation with evidence checking.
3. Human-in-the-loop policy review with interrupts and checkpoints.

This research is directly relevant to my AI Personal Finance Agent project because my application uses LangGraph to manage financial state, conditional workflow transitions, purchase history, and recalculation.

The paper helped me understand why explicit state management and conditional routing are important for reliable AI agents.

## Figure, Algorithm, or Experiment to Explain

I will explain Figure 1, which presents high-level workflow diagrams for the three LangGraph examples.

The figure demonstrates how a workflow can follow different paths depending on its current state.

For example, a failed validation can lead to a retry, weak evidence can trigger another retrieval attempt, and a high-risk decision can pause for human review.

This is related to my project because the financial workflow also uses state and conditional transitions to handle additional purchases, purchase cancellation, and recalculation of savings.

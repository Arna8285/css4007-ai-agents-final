# Research Paper Selection — Semester Week 14 (A level)

## Title

From Static Templates to Dynamic Runtime Graphs: A Survey of Workflow Optimization for LLM Agents

## Authors

Ling Yue, Kushal Raj Bhandari, Ching-Yun Ko, Dhaval C Patel, Shuxin Lin, Nianjun Zhou, Jianxi Gao, Pin-Yu Chen, and Shaowu Pan.

## Original Public Release Date

23 March 2026 (first public release on arXiv).

## Paper Link

https://aclanthology.org/2026.findings-emnlp.1393/

## Relevance and Technical Contribution

This paper studies how workflows for Large Language Model (LLM) agents can be organized and optimized.

It introduces the concept of Agentic Computation Graphs, which combine LLM calls, retrieval, tool usage, code execution, memory updates, and verification.

The paper compares static workflows, which are defined before execution, with dynamic workflows, which can be selected or changed depending on the task.

This research is relevant to my AI Personal Finance Agent because my project uses a structured workflow with conditional routing, tool execution, and state management.

My project uses a predefined LangGraph workflow where transitions depend on the current financial state and user actions.

## Figure, Algorithm, or Experiment to Explain

I will explain the paper's comparison of static and dynamic agent workflows.

A static workflow follows a predefined structure. A dynamic workflow can adapt its structure according to the task or execution results.

This comparison is relevant to my project because the AI Personal Finance Agent uses a predefined LangGraph workflow with conditional transitions.

For example, the workflow can evaluate an additional purchase, update the purchase history, cancel a purchase, and recalculate projected savings.

This demonstrates how structured workflows and state management help organize multi-step AI agent tasks.

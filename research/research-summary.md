# Research Paper Summary

## 1. Paper Information

**Title:** From Static Templates to Dynamic Runtime Graphs: A Survey of Workflow Optimization for LLM Agents

**Authors:** Ling Yue, Kushal Raj Bhandari, Ching-Yun Ko, Dhaval C Patel, Shuxin Lin, Nianjun Zhou, Jianxi Gao, Pin-Yu Chen, Shaowu Pan.

**Affiliations:** Rensselaer Polytechnic Institute and IBM Research.

**Year:** 2026

**Publication:** Findings of the Association for Computational Linguistics: EMNLP 2026.

**Pages:** 29630–29658.

**DOI:** 10.18653/2026.findings-emnlp.1393

**Official paper:** https://aclanthology.org/2026.findings-emnlp.1393/

## 2. Research Overview

This survey studies how workflows for Large Language Model (LLM)-based agents are designed and optimized.

The authors describe agent workflows as Agentic Computation Graphs (ACGs). These workflows can combine LLM calls, information retrieval, tool use, code execution, memory updates, and verification.

The paper distinguishes two main approaches:

- **Static workflows:** the workflow structure is defined before deployment.
- **Dynamic workflows:** the workflow can be selected, generated, or revised for a particular task before or during execution.

The paper also discusses workflow optimization, evaluation methods, execution costs, and reliability.

## 3. Main Research Ideas

The paper highlights three important dimensions:

1. When the workflow structure is determined.
2. Which part of the workflow is optimized.
3. Which evaluation signals are used to measure the results.

It also explains the difference between reusable workflow templates, graphs created for individual runs, and execution traces.

## 4. Connection to Our AI Personal Finance Agent

Our project uses LangGraph to implement a structured financial assistant workflow.

The workflow includes:

- Financial data validation.
- Conditional action routing.
- Purchase analysis.
- Financial decision-making.
- Purchase history updates.
- Purchase cancellation and recalculation.
- Execution state and stopping conditions.

Our current implementation is a static workflow with conditional routing. Its structure is defined in advance, while transitions depend on the current state and decisions.

The research paper provides a useful theoretical foundation for understanding this design and identifying possible future improvements.

## 5. Conclusion

This paper is relevant to our project because it explains how structured workflows support multi-step LLM agent execution.

It helps us understand the difference between static and dynamic workflows and provides ideas for evaluating and improving AI agent systems.

## 6. Reference

Yue, L., Bhandari, K. R., Ko, C.-Y., Patel, D. C., Lin, S., Zhou, N., Gao, J., Chen, P.-Y., & Pan, S. (2026). From Static Templates to Dynamic Runtime Graphs: A Survey of Workflow Optimization for LLM Agents. Findings of the Association for Computational Linguistics: EMNLP 2026, 29630–29658.

https://doi.org/10.18653/2026.findings-emnlp.1393

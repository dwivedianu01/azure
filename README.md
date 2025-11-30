# Azure AI Chat & RAG Example

This repository demonstrates how to build a **Python program that integrates Azure OpenAI models with Azure Cognitive Search** for interactive question answering and retrieval-augmented generation (RAG). The example uses the **GPT-4o-mini** model deployed on Azure and shows how to query your own data in JSON or other searchable formats.

---

## Features

- Interactive chat with **Azure OpenAI GPT models**.
- Retrieval-Augmented Generation (RAG) using **Azure Cognitive Search**.
- Search JSON documents or structured data and answer questions using GPT.
- Example code is compatible with **Developer Tier** deployments (GPT-4o-mini).
- Streamlined Python code for beginners to get started with Azure AI services.

---

## Prerequisites

- Python 3.10+
- Azure subscription
- Azure OpenAI resource (Developer Tier or Standard SKU)
- Azure Cognitive Search resource with an index containing your data
- Required Python packages:

```bash
pip install openai azure-search-documents azure-core

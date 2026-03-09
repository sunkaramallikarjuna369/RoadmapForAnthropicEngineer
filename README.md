# 🚀 Complete Zero-to-Hero Roadmap: Become an Anthropic AI Engineer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Last Updated](https://img.shields.io/badge/Last%20Updated-March%202026-blue.svg)]()
[![Topics](https://img.shields.io/badge/Topics-50%2B-green.svg)]()
[![Capstone Projects](https://img.shields.io/badge/Capstone%20Projects-5-orange.svg)]()

> **Complete zero-to-hero roadmap to become an Anthropic AI Engineer — with working code, visual guides, and capstone projects.**

---

## 🗺️ Visual Roadmap

```mermaid
graph LR
    A[00 Prerequisites] --> B[01 Claude API]
    B --> C[02 Prompt Eng]
    C --> D[03 Claude Code]
    D --> E[04 MCP]
    E --> F[05 Tool Use]
    F --> G[06 RAG]
    G --> H[07 Agents]
    H --> I[08 Safety]
    I --> J[09 Production]
    J --> K[10 Capstone]
```

---

## 📚 Learning Path

| # | Folder | Topics | Estimated Time | Difficulty |
|---|--------|--------|---------------|------------|
| 00 | [Prerequisites](./00_Prerequisites/) | Python, APIs, JSON, Git, CLI | 5 hours | ⭐ |
| 01 | [Claude API Fundamentals](./01_Claude_API_Fundamentals/) | What is Claude, API Keys, First Call, Messages API, Models & Pricing | 4 hours | ⭐⭐ |
| 02 | [Prompt Engineering](./02_Prompt_Engineering/) | Prompts, System Prompts, Few-Shot, CoT, XML Tags, Temperature, Anti-Patterns | 6 hours | ⭐⭐ |
| 03 | [Claude Code](./03_Claude_Code/) | What is Claude Code, Install, Commands, CLAUDE.md, Custom Commands, MCP, GitHub | 5 hours | ⭐⭐⭐ |
| 04 | [MCP (Model Context Protocol)](./04_MCP_Model_Context_Protocol/) | What is MCP, How It Works, Built-in Servers, Playwright, Custom Servers, Production | 6 hours | ⭐⭐⭐ |
| 05 | [Tool Use & Function Calling](./05_Tool_Use_And_Function_Calling/) | What is Tool Use, Defining Tools, Tool Loops, Parallel Tools, Real-World Examples | 5 hours | ⭐⭐⭐ |
| 06 | [RAG](./06_RAG_Retrieval_Augmented_Generation/) | What is RAG, Embeddings, Vector DBs, Building RAG, Chunking, Advanced Patterns | 7 hours | ⭐⭐⭐⭐ |
| 07 | [AI Agents](./07_AI_Agents/) | What is an Agent, Agent Loop, Memory, Multi-Agent, Evaluation, Production Agent | 8 hours | ⭐⭐⭐⭐ |
| 08 | [Safety & Responsible AI](./08_Safety_And_Responsible_AI/) | Constitutional AI, Guardrails, Prompt Injection, Sensitive Data, Checklist | 4 hours | ⭐⭐⭐ |
| 09 | [Production Deployment](./09_Production_Deployment/) | Rate Limits, Error Handling, Cost Optimization, Monitoring, Caching, AWS Deploy | 7 hours | ⭐⭐⭐⭐ |
| 10 | [Capstone Projects](./10_Capstone_Projects/) | Support Bot, Code Review Agent, RAG Analyzer, Research System, Full-Stack App | 15 hours | ⭐⭐⭐⭐⭐ |

**Total Estimated Time: ~72 hours** (self-paced, take your time!)

---

## 🎯 How to Use This Repo

### 👶 Complete Beginner (No coding experience)
Start at **00_Prerequisites** and work through every folder in order. Do not skip anything. Each topic builds on the previous one.

### 🧑‍💻 Developer (Know Python, new to AI)
Skim **00_Prerequisites**, then start at **01_Claude_API_Fundamentals**. You will move quickly through the first few folders.

### 🤖 AI Practitioner (Used other LLM APIs)
Jump to **02_Prompt_Engineering** or **03_Claude_Code** and focus on Anthropic-specific features like XML tags, MCP, and Claude Code.

### 🏗️ Building Something Now
Go straight to **10_Capstone_Projects** for full working examples, then reference earlier folders as needed.

---

## ✅ Prerequisites Checklist

Before you start, make sure you have:

- [ ] A computer with internet access (Mac, Windows, or Linux)
- [ ] Python 3.8+ installed ([Download Python](https://www.python.org/downloads/))
- [ ] A text editor or IDE (VS Code recommended)
- [ ] A free GitHub account ([Sign up](https://github.com/))
- [ ] An Anthropic API account ([Sign up](https://console.anthropic.com/))
- [ ] Enthusiasm to learn! 🎉

---

## 📁 Repository Structure

```
RoadmapForAnthropicEngineer/
│
├── README.md                          ← You are here
│
├── 00_Prerequisites/                  ← Python, APIs, JSON, Git, CLI
├── 01_Claude_API_Fundamentals/        ← Your first Claude API call
├── 02_Prompt_Engineering/             ← Write effective prompts
├── 03_Claude_Code/                    ← AI assistant in your terminal
├── 04_MCP_Model_Context_Protocol/     ← Connect Claude to anything
├── 05_Tool_Use_And_Function_Calling/  ← Give Claude superpowers
├── 06_RAG_Retrieval_Augmented_Generation/ ← Knowledge-powered AI
├── 07_AI_Agents/                      ← Autonomous AI systems
├── 08_Safety_And_Responsible_AI/      ← Build AI responsibly
├── 09_Production_Deployment/          ← Ship to production
└── 10_Capstone_Projects/              ← Build real projects
```

Each topic folder contains:
- **README.md** — Main learning document with explanations and code
- **index.html** — Interactive visual learning page (open in browser)
- **example.py** — Working Python code you can run
- **exercises.md** — Hands-on practice exercises with solutions
- **quiz.md** — Test your understanding (5 questions per topic)

---

## 🚀 Quick Start

```bash
# Clone this repository
git clone https://github.com/sunkaramallikarjuna369/RoadmapForAnthropicEngineer.git

# Navigate into it
cd RoadmapForAnthropicEngineer

# Start with Prerequisites
cd 00_Prerequisites/01_Python_Basics

# Read the lesson
# Open README.md in your editor, or open index.html in your browser

# Run the example
python example.py

# Do the exercises
# Open exercises.md and work through them

# Test yourself
# Open quiz.md and answer the questions

# Move to the next topic!
cd ../02_APIs_And_HTTP
```

---

## 🤝 Contributing

Found a typo? Have a better example? Want to add a topic? Contributions are welcome!

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/amazing-improvement`)
3. Commit your changes (`git commit -m 'Add amazing improvement'`)
4. Push to the branch (`git push origin feature/amazing-improvement`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## ⭐ Star This Repo

If you find this roadmap helpful, please give it a star! It helps others discover it too.

---

**Built with ❤️ for the AI engineering community**

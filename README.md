# 🤖 DevAI-Crew: Autonomous Multi-Agent Software Engineer

DevAI-Crew is a production-grade, self-healing Multi-Agent Generative AI engine engineered to automate the end-to-end software development lifecycle. Moving beyond basic static chat prompts, this platform orchestrates a team of specialized AI agents working sequentially to translate natural language user requirements into execution-ready, fully validated software applications.

Built using the **CrewAI** orchestrator and hardware-accelerated **Groq LPUs**, the engine dynamically creates files, auto-resolves third-party dependencies, runs the code inside an isolated subprocess sandbox, and utilizes a real-time **self-healing compilation loop** to debug and repair runtime exceptions autonomously.

---

## 🚀 Core Features

- **Multi-Agent Orchestration:** Deploys dedicated AI roles (Architect, Resolver, Debugger) with unique goals and structural backstories.
- **Dynamic Dependency Resolution:** Automaterializes required packages using background `pip` subprocess tracking without manual intervention.
- **Self-Healing Execution:** Executes scripts locally; if a traceback exception triggers, the debugger consumes the log and automatically patches the code.
- **Blazing Fast Processing:** Routed via **Groq LPU hardware APIs** (`Llama-3.3-70B`) to execute generation, testing, and debugging workflows within seconds.
- **Next-Gen Web UI:** A dual split-screen panel layout displaying generated code on the left and production terminal execution logs on the right.

---

## 📂 Project Directory Structure

The repository implements modular software design principles:

```text
devai-crew/
│
├── .env                        # Secure credentials store (Groq API Key)
├── requirements.txt            # Unified application dependencies
├── app.py                      # Split-screen Streamlit Web UI
├── main.py                     # CLI Interactive Terminal Mode
├── memory.json                 # Self-correcting trace error database
│
├── agents/                     # Specialized Agent Framework package
│   ├── __init__.py             # Namespace declaration
│   ├── coder.py                # Code Generation setup (Llama-3.3-70B)
│   ├── debugger.py             # Self-Healing repair engine setup (Llama-3.3-70B)
│   ├── dependency_resolver.py  # Zero-shot requirements extractor (Llama-3.1-8B)
│   ├── executor.py             # Core pipeline workflow manager & sanitizer
│   ├── installer.py            # Dynamic subprocess package downloader
│   ├── memory.py               # Local historical execution state buffer
│   ├── parser.py               # Markdown regex code abstraction utility
│   ├── runner.py               # Subprocess code execution isolation box
│   └── validator.py            # AST (Abstract Syntax Tree) logical checker
│
└── generated/                  # Dynamic export directory for AI outputs
```

---

## ⚙️ How It Works (System Workflow)

1. **Phase 1: Generation** — The user inputs a software requirement. The **Coder Agent** designs the algorithm structure and outputs raw code.
2. **Phase 2: Resolution** — The **Resolver Agent** identifies missing external imports, passing them to the **Installer Module** to securely download dependencies in the background.
3. **Phase 3: Self-Healing Loop** — The script is written to the `/generated` directory. The **Validator** checks syntax via AST, and the **Runner** executes the script with a 15-second timeout safeguard. If a crash occurs, the **Debugger Agent** analyzes the traceback log and updates the file dynamically.

---

## 🛠️ Step-by-Step Installation

Follow these quick setup steps to run the engine locally:

### 1. Clone the Repository & Navigate
```bash
git clone https://github.com
cd devai-crew
```

### 2. Set Up a Virtual Environment & Activate
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory and insert your free **Groq Cloud API Key**:
```env
GROQ_API_KEY=gsk_your_actual_free_api_key_here
```

---

## 🖥️ Usage Instructions

### Run via Web UI (Streamlit Dashboard)
Launch the side-by-side graphical interface workspace in your browser:
```bash
streamlit run app.py
```

### Run via CLI (Terminal Mode)
Launch the lightweight interactive terminal pipeline script directly:
```bash
python main.py
```

---

## 🛡️ License
Distributed under the MIT License. See `LICENSE` for more information.

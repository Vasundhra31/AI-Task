<div align="center">
  <a href="https://youtu.be/b7kk768JEws">
    <img src="https://img.youtube.com/vi/b7kk768JEws/0.jpg" alt="DeepSeek Harness with Local Ollama: Complete Free Setup Guide">
  </a>
  <h3>📺 <a href="https://youtu.be/b7kk768JEws">Watch the full tutorial on YouTube</a></h3>
</div>

# 🤖 DeepSeek Harness (`dsh`) — Quickstart & Provider Guide


> **DeepSeek Harness (`dsh`)** is an open-source, composability-first AI agent harness powered by the [Cordis micro-kernel](https://github.com/cordiverse/cordis). Every agent capability — models, sandboxed shell tools, file editing, subagents, and web UIs — is a mounted plugin.

---

## 📸 Visual Overview

* 🎨 **Visual Editorial Presentation:** [assets/deepseek_harness_overview.html](assets/deepseek_harness_overview.html)
* 📄 **Overview Markdown Report:** [assets/deepseek_harness_overview.md](assets/deepseek_harness_overview.md)


---

## ⚡ Quick Start

### 🪟 For Windows Users (PowerShell)

#### Step 1: Check or Install Node.js (Requires Node.js >= 22)

Open **PowerShell** and check your Node.js version:

```powershell
node -v
```

* If it returns **`v22.x.x`** or higher (e.g. `v24.x.x`), you're ready! Skip to Step 2.
* If Node.js is **not installed** or outdated, install the latest LTS version by running this in PowerShell:

```powershell
winget install OpenJS.NodeJS.LTS
```

*(Restart your PowerShell window after installation completes).*

#### Step 2: Launch DeepSeek Harness Web UI

Paste and run this command in **PowerShell**:

```powershell
npx @deepseek-ai/dsh web
```

Once running, open your browser to **`http://127.0.0.1:3080`**.

---

### 🐧 🍎 For Linux / macOS Users (Terminal / Bash)

#### Step 1: Install Node.js v22 via nvm

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash
nvm install 22
nvm use 22
```

#### Step 2: Launch Web UI

```bash
npx @deepseek-ai/dsh web
```

---

### 🛠️ Alternative: Run from Source

```bash
git clone https://github.com/deepseek-ai/deepseek-harness.git
cd deepseek-harness
pnpm install
pnpm run build
pnpm dsh web
```


---

## 🛠️ Provider Setup Instructions

DeepSeek Harness supports multiple LLM providers: **DeepSeek Native API**, **OpenRouter**, and **Local Ollama**.

```
                         ┌─────────────────────────────────┐
                         │       DeepSeek Harness Web UI   │
                         └────────────────┬────────────────┘
                                          │
                  ┌───────────────────────┼───────────────────────┐
                  ▼                       ▼                       ▼
       ┌────────────────────┐  ┌────────────────────┐  ┌────────────────────┐
       │   DeepSeek API     │  │     OpenRouter     │  │    Ollama Local    │
       │ Native Provider    │  │  Catalog Provider  │  │  Custom Provider   │
       │ api.deepseek.com   │  │   openrouter.ai    │  │  localhost:11434   │
       └────────────────────┘  └────────────────────┘  └────────────────────┘
```

---

### Method 1: DeepSeek Native API (Official)

1. Open Web UI at `http://127.0.0.1:3080`.
2. Go to **Settings ➔ Models**.
3. Locate the **DeepSeek** card.
4. Enter your API Key from [platform.deepseek.com](https://platform.deepseek.com).
5. Click **Apply / Save**. *(Stored in `$DSH_HOME/.credentials.yaml`)*.

---

### Method 2: OpenRouter (Multi-Model Cloud Gateway)

OpenRouter grants access to dozens of top models via a single API key, including free tier models.

1. Go to **Settings ➔ Models**.
2. Scroll to **Add provider** and select **openrouter** from the catalog list.
3. Paste your OpenRouter API Key (get one from [openrouter.ai/keys](https://openrouter.ai/keys)).
4. Select your preferred default model:
   * `liquid/lfm-2.5-2.6b:free` *(Free reasoning model)*
   * `nvidia/nemotron-3-5-lightning:free` *(Free fast inference)*
   * `deepseek/deepseek-r1:free` *(Free reasoning model)*
   * `anthropic/claude-3.5-sonnet` *(Paid, top benchmark model)*
5. Click **Apply**.
6. Switch to the **Chat** tab, click the model dropdown at the top, and select your OpenRouter model.

---

### Method 3: Local Ollama (100% Offline & Free)

Ollama allows running open-weights models (like DeepSeek-R1, Qwen2.5-Coder, Liquid AI) locally on your GPU/CPU with zero API costs.

#### Step 3.1: Start Ollama & Pull a Model

Make sure Ollama is installed and running on your machine:

```bash
# Start Ollama service (if not running)
ollama serve

# Pull your preferred coding or reasoning model
ollama pull qwen2.5-coder:7b
# OR
ollama pull lfm2.5-vl-3b
```

#### Step 3.2: Configure Custom Provider in DSH Web UI

1. Open **Settings ➔ Models** in DeepSeek Harness.
2. Scroll down to the bottom of the page and click **Add a custom provider**.
3. Fill in the exact fields shown in the Custom Provider form:
   * **Provider ID:** `ollama` *(must be a lowercase identifier)*
   * **Display name:** `Ollama Local` *(or `ollama`)*
   * **Base URL:** `http://localhost:11434/v1`
   * **API protocol:** Select **`openai-completions`** from the dropdown menu
   * **API key:** Enter any dummy API key (e.g. `ollama`)
4. Add your installed local models under **Models**:
   * **Automatic Fetch:** Click **Fetch available models** at the top-right of the Models card to query Ollama's `http://localhost:11434/v1` endpoint and import your installed models.
   * **Manual Entry:** Click **Add model** at the bottom of the card and type your model ID (e.g. `qwen2.5-coder:7b`).
5. Click **Save Provider**.
6. Return to the **Chat** tab and select your model under the **`ollama`** provider header in the model picker.


#### Step 3.3: (Optional) Vision Model Configuration for Ollama

If using local vision models (e.g. `llama3.2-vision:11b`), configure `$DSH_HOME/settings.yaml`:

```yaml
llm-pi-ai:
  providers:
    ollama:
      api: openai-completions
      baseURL: http://localhost:11434/v1
      defaultInput: [text, image]
      models:
        - id: llama3.2-vision:11b
          input: [text, image]
```

---

## 🚀 Ready-to-Test Prompts

Once configured, test DeepSeek Harness with these single-file Python (`.py`) and single-file HTML (`.html`) developer prompts:

### 🧪 Test Prompt 1 — Python API Scraper & Data Report (`app.py`)
```text
Create a single-file Python script `app.py` using `urllib.request` and `json` to fetch public data from a JSON API, parse top items, and save the result into a clean formatted markdown report `data_summary.md`. Run the script to verify output.
```

### 🧪 Test Prompt 2 — Single-File Interactive HTML Dashboard (`dashboard.html`)
```text
Create a standalone, single-file HTML dashboard `dashboard.html` with inline CSS and inline JavaScript. Include a responsive dark-mode layout with visual KPI metric cards, a formatted data table, and smooth hover micro-animations.
```

### 🧪 Test Prompt 3 — Python Workspace Code Analyzer (`analyzer.py`)
```text
Create a single-file Python script `analyzer.py` that scans the current project directory, calculates total lines of code and file size metrics grouped by file extension, and prints a formatted summary table in the terminal.
```

### 🧪 Test Prompt 4 — Python Web Utility Server (`server.py`)
```text
Write a single-file Python script `server.py` using Python's built-in `http.server` module that provides a lightweight JSON HTTP server with endpoints for health checks and text string processing. Run the server and test it using a python command.
```


---

## 🔍 Trajectory View & Debugging

DeepSeek Harness includes an **Append-Only Trajectory View**:
* Click the **Trajectory** tab next to **Chat** to watch the AI's internal thought chain, tool invocations (`str_replace_editor`, bash calls), and subagent executions in real-time.
* You can rewind, fork, or replay any session state at any step.

---

## ❓ Troubleshooting

| Error Code / Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `MISSING_CREDENTIAL` | Missing API key for target provider. | Enter key in **Settings ➔ Models** or export env variable. |
| `UNKNOWN_MODEL` | Unrecognized model string. | Add model ID to Custom Provider settings or fetch catalog. |
| `401 Unauthorized` | Invalid key or target endpoint unreachable. | Check API key or verify Ollama is active on `http://localhost:11434`. |
| `Image refused before sending` | Model modal input unflagged for vision. | Add `input: [text, image]` to `$DSH_HOME/settings.yaml`. |

---

## 📜 License & Community

* **License:** Open Source under the MIT License.
* **GitHub Repository:** [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)
* **Discord Community:** [DeepSeek Harness Discord](https://discord.gg/Ycq5dCaS4)

---

## 🏷️ Keywords & SEO Tags

`DeepSeek Harness` `DeepSeek AI` `Local Ollama Setup` `OpenRouter Free Models` `Cordis Micro-Kernel` `AI Agent Harness` `AI Coding Assistant` `Qwen2.5-Coder` `DeepSeek R1` `100% Free AI Pair Programmer`



---

## Practical Setup and Testing

This repository documents the setup and testing of DeepSeek Harness in GitHub Codespaces.

### Environment
- Node.js: v24.22.2
- npm: 11.19.1
- Package: @deepseek-ai/dsh
- Version: 0.3.0-rc.4
- AI provider: OpenRouter
- Model: DeepSeek V4 Flash Latest

### Testing Performed
1. Launched the DeepSeek Harness web interface.
2. Configured GitHub Codespaces port forwarding.
3. Connected the OpenRouter provider.
4. Configured the model output limit.
5. Tested the AI response.
6. Asked the agent to create and run a Python program.

### Python Test
File: `hello.py`

```python
print("Hello from DeepSeek Harness!")
```

Expected output: `Hello from DeepSeek Harness!`

Result: Successful.

### Terminal Recordings
- `recordings/deepseek-harness-setup.cast` – Initial setup and configuration.
- `recordings/deepseek-harness-restart.cast` – Restart and testing session.

Sensitive token values were redacted from the recordings before publication.

### Conclusion
The setup demonstrated an AI coding environment capable of generating files, editing code and executing a Python program through an AI agent.

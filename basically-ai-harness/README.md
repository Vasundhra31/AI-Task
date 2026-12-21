# mini-ai-harness

A minimal TypeScript implementation of two kinds of AI harness, built for a talk on **harness engineering** at AI Engineer Europe 2026.

Read the full write-up, with every step explained: [What Is an Agent Harness?](https://tej.as/blog/what-is-an-agent-harness). Watch the talk: [Harnesses in AI: A Deep Dive](https://www.youtube.com/watch?v=C_GG5g38vLU).

---

## What is an AI harness?

An AI harness is the infrastructure that gives an AI model tools and manages input/output behind the scenes, ensuring the model has the tools, context, and environment to do what's asked. It's the scaffolding that wraps around an LLM to make it useful for real-world tasks — not just answering one prompt, but doing actual work in a loop.

The clearest one-liner: **an AI harness is everything except the model weights.**

In practice that means: tool interfaces, context and memory handling, guardrails, verification steps, approval gates, logging, and recovery loops. Anthropic refers to their Claude Agent SDK as a "general-purpose agent harness" that provides built-in context management and tool use so Claude can function as a long-running assistant. OpenAI describes the same idea as orchestration. Anthropic calls the context layer context engineering.

---

## What is harness engineering?

The term crystallized in February 2026 when Mitchell Hashimoto — co-founder of HashiCorp and creator of Terraform — published a blog post giving the practice a name:

> Whenever an agent makes a mistake, you engineer the environment so it won't make that mistake again.

Days later, OpenAI used the same phrase describing how they built an internal beta product: roughly one million lines of code, written entirely by agents, shipped in five months, with no manually written source code. Their key insight:

> When something failed, the fix was almost never "try harder." Human engineers always stepped in and asked: what capability is missing, and how do we make it both legible and enforceable for the agent?

Harness engineering shifts the engineer's job from writing code to designing environments, specifying intent, and providing structured feedback. The harness is the moat. The model is rented.

According to Thoughtworks and OpenAI, a harness has three core components:

1. **Context engineering** — deciding what information to include or exclude at each model call: isolation (keep subtasks separate), reduction (drop stale data to avoid context rot), retrieval (inject fresh docs or search results at the right time).
2. **Architectural constraints** — enforced not just by the model, but by deterministic linters, structural tests, and guardrails the model cannot bypass.
3. **Verification and feedback loops** — the harness checks outputs, runs evaluation steps, and if something is wrong, surfaces it so the agent or the engineer can fix it.

---

## The two meanings of "harness" — and why both are in this repo

The word has two distinct usages and conflating them causes real confusion.

| | Eval harness | Agent harness |
|---|---|---|
| **Origin** | ML research, 2021 | Agentic engineering, 2026 |
| **Example** | EleutherAI's LM Evaluation Harness | Claude Agent SDK, this repo |
| **Purpose** | Measure model quality against known answers | Enable a model to act in the real world |
| **Input** | Fixed dataset | Open-ended task |
| **Output** | Scores and pass/fail | Answer + tool call log |
| **Loop** | One call per test case | Iterates until done or guardrail fires |
| **Tools** | None | Yes — the whole point |
| **Guardrails** | Not needed | Essential |
| **State** | Stateless test cases | Conversation history across turns |

EleutherAI's LM Evaluation Harness (2021) described itself as "a framework for few-shot evaluation of autoregressive language models." That's the older meaning. The agent harness is newer and fundamentally different in purpose.

Both are in this repo so you can see them side by side.

---

## What's in this repo

```text
eval/        ← the eval harness (older meaning)
agent/       ← the agent harness (newer meaning)
screenshots/ ← visual evidence from the browser demonstration
```

### `eval/` — test a model against known answers

```text
dataset → model → scorer → pass/fail → summary
```

| File | Part | What it does |
|---|---|---|
| `1-dataset.ts` | Dataset | Fixed test cases with known expected outputs. Designed to trigger common hallucinations — the "obvious" answer is usually wrong. |
| `2-model.ts` | Model | Calls an OpenRouter model with a prompt and returns a string. |
| `3-scorers.ts` | Scorers | `exactMatch`, `contains`, and `keywords` — normalizes number words ("Three" → "3") before comparing. |
| `4-runner.ts` | Runner | Loops over test cases, scores each response, and tracks whether the model fell for the trap answer. |
| `5-index.ts` | Output | Runs the configured model against the dataset and prints the results. |

Run the evaluation harness:

```sh
npm run eval
```

**Latest successful evaluation:**

- Model: `anthropic/claude-haiku-4.5`
- Tests passed: 8 / 8
- Traps triggered: 0
- Average score: 1.00
- Average latency: approximately 1122 ms

These results represent one successful run. Latency and model responses can vary between runs.

### `agent/` — give a model a task and an environment

```text
task → [tools + context + guardrails + loop] → result
```

| File | Part | What it does |
|---|---|---|
| `1-tools.ts` | Tool registry | `createTools(session)` creates browser tools bound to the browser session supplied by the harness. |
| `2-model.ts` | Model client | Connects to OpenRouter through the OpenAI SDK. |
| `3-context.ts` | Context / state | Builds the initial system and user messages for a new task. |
| `4-guardrails.ts` | Guardrails | Checks the maximum iteration count and maximum context message count before each model call. |
| `5-loop.ts` | Agent loop | Calls the model, executes requested tools, feeds results back into the conversation, and repeats until the model answers or a guardrail stops it. |
| `6-harness.ts` | The harness | Manages browser startup, tool creation, context creation, loop execution, and browser cleanup. |
| `7-index.ts` | Entry point | Defines the model and task, then starts the agent through `runHarness()`. |
| `browser.ts` | Environment | Provides a Playwright `BrowserSession` for browser interaction. |

Run the agent:

```sh
npm run agent
```

In GitHub Codespaces or another headless Linux environment, run the browser agent with:

```sh
xvfb-run -a npm run agent
```

---

## How the agent demo works

The agent performs a read-only task using live Hacker News data.

**Task:** Read the top story on Hacker News and report its exact title and score.

The agent:

1. Opens Hacker News using Playwright.
2. Retrieves ranked stories using `browser_get_stories`.
3. Reads the page using `browser_get_text` to find the score.
4. Reports the title and score without clicking, voting, or upvoting.

**Successful demonstration:**

- Model: `anthropic/claude-haiku-4.5`
- Browser tool calls: `browser_navigate`, `browser_get_stories`, `browser_get_text`
- Iterations: 3 (latest successful run; may vary)
- Result: Story title and score successfully retrieved.

The story title and score are live Hacker News data and may change.

The agent uses an iterative tool-calling loop, feeding tool results back into the model until it produces a final answer.

### Visual demonstration

The following screenshot was captured using Playwright while visiting Hacker News:

![Hacker News website captured by Playwright](screenshots/hacker-news.png)

---

## The harness owns the environment

The architectural decision that makes this a reusable harness rather than just a loop with tools is that the harness manages the complete browser lifecycle.

```text
7-index.ts
    |
    v
runHarness()
    |
    ├── session = new BrowserSession()
    ├── await session.open()
    ├── tools = createTools(session)
    ├── messages = createContext(task)
    ├── result = await runLoop(...)
    └── await session.close()
```

Tools receive the browser session through dependency injection. They do not manage the browser lifecycle themselves.

The harness opens the browser, creates the tools and context, runs the agent loop, and ensures the browser is closed when execution finishes or an error occurs.

This separation makes the agent easier to reuse, test, and maintain.

---

## Setup

### 1. Clone the repository

```sh
git clone <repository-url>
cd mini-ai-harness
```

### 2. Install dependencies

```sh
npm install
```

### 3. Configure the API key

```sh
cp .env.example .env
```

Add your OpenRouter API key to `.env`:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Get an API key at [openrouter.ai](https://openrouter.ai).

Never commit your `.env` file or expose your API key.

### 4. Install Playwright Chromium

```sh
npx playwright install chromium
```

### 5. Run the evaluation harness

```sh
npm run eval
```

### 6. Run the browser agent

For a normal environment:

```sh
npm run agent
```

For GitHub Codespaces or another headless Linux environment:

```sh
xvfb-run -a npm run agent
```

### 7. Check TypeScript

```sh
npx tsc --noEmit
```

---

## Technologies used

- **TypeScript** — application logic and type safety.
- **Node.js** — runtime environment.
- **OpenAI SDK** — model API integration.
- **OpenRouter** — access to language models.
- **Playwright** — browser automation.
- **tsx** — running TypeScript files directly.

---

## Sources

- Mitchell Hashimoto, [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey) (February 2026) — harness engineering and agentic development.
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — context engineering as a core component of agent systems.
- EleutherAI, [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) — the older evaluation harness meaning.
- [What Is an Agent Harness?](https://tej.as/blog/what-is-an-agent-harness) — practical explanation of agent harnesses.
- [Harnesses in AI: A Deep Dive](https://www.youtube.com/watch?v=C_GG5g38vLU) — talk on harness engineering.

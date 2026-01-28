# Blog Post Plan: "Building a Proper Agentic Application" by The FastAPI Expert

**Author:** Marcelo Trylesinski
**Target reading time:** 8-10 mins
**Categories:** `Pydantic Logfire`, `FastAPI`, `Pydantic AI`, `Observability`, `Evals`

---

## Concept

Build a complete example app using the full Pydantic stack:
- **FastAPI** — Web framework to expose the agent
- **PydanticAI** — Agentic framework to build the agent
- **Logfire** — Observability to monitor the application
- **Pydantic Evals** — Evaluation framework to evaluate the agent

The post is a complete guide from beginning to end, covering the full lifecycle: building, observing, testing, and iterating on your AI-powered API. Designed to be shared with colleagues and coding agents alike.

---

## Proposed Structure

### 1. Introduction ✅ (written)
- Author intro: Marcelo Trylesinski, maintainer of Starlette, Uvicorn, PydanticAI, Logfire, MCP Python SDK
- Light-hearted tone with experience joke
- Clear list of technologies and what each does
- Framing as a complete guide to share with colleagues and coding agents

### 2. Building the Agent 🔄 (in progress)
- **Why use an agentic framework vs LLM SDK directly?**
  - PydanticAI handles the agentic loop
  - Provider agnostic (easy to switch providers)
  - Flexible for provider-specific features
  - Modern library built by Pydantic
- Define the agent with PydanticAI
- Show the basic agent setup

### 3. Instrumenting PydanticAI with Logfire
- Add Logfire to the agent
- Show auto-instrumentation of LLM calls
- Walk through a trace: agent span, LLM call details (model, tokens, duration)
- Debugging agent behavior before exposing it

### 4. Exposing with FastAPI
- Create the FastAPI endpoint(s)
- Define Pydantic models for requests/responses
- Wire the agent into the endpoint
- Project structure

### 5. Instrumenting FastAPI with Logfire
- `logfire.instrument_fastapi(app)`
- Full trace: HTTP request → Agent → LLM calls
- Debugging slow responses and errors in production

### 6. Testing Your AI-Powered API
- **Why not `TestModel`?** — Downsides of mocking LLM responses
  - You're testing your mock, not your agent
  - Mocks drift from real model behavior
- **VCR-style testing** — Record real LLM interactions, replay in CI
  - Realistic responses without API costs on every run
  - When to re-record (model updates, prompt changes)
- **Integration testing FastAPI** — `TestClient` with recorded agent responses

### 7. Evaluating with Pydantic Evals
- **What is Pydantic Evals** — Systematic evaluation framework for AI agents
- **Building your eval dataset**
  - Export real production examples from Logfire
  - Turn actual failures into test cases
- **Running evals**
  - Define evaluation criteria
  - Score agent responses
  - Track improvement over time
- **The feedback loop**
  - Production data → Evals → Prompt changes → Better production results

### 8. Conclusion
- Recap of the full stack: FastAPI + PydanticAI + Logfire + Pydantic Evals
- Link to complete example code
- Call to action

---

## Open Questions

1. **App idea** — What will the example agent actually do? (Chat API, Document Q&A, Code Review Bot, Smart Todo, etc.)

2. **LLM provider** — OpenAI, Anthropic, or keep it generic/configurable?

3. **Screenshots** — Include Logfire screenshots showing PydanticAI traces?

---

## Tone & Style

- Light-hearted, approachable (emojis, jokes)
- Hands-on, tutorial style
- Code-heavy with explanations
- Developer-first, practical focus
- "Here's how we actually do it" not just theory
- Complete guide suitable for sharing with coding agents

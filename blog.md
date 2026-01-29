# Building a Proper Agentic Application by The FastAPI Expert

In this blog post, we will explore how to build a proper agentic application using the Pydantic stack.

I'm Marcelo Trylesinski, maintainer of Starlette, Uvicorn, PydanticAI, Logfire, and the MCP Python SDK, and I work at Pydantic.
Nice to meet you! :wave:

Since I have [4+ years of experience with AI](https://x.com/tiangolo/status/1281946592459853830?lang=en)... :wink:
Kidding - but I'd like to share a bit of what I know about building a good code structure for your agentic application.

The idea of this post is to showcase some technologies, and how to use them together:

- FastAPI: web framework, we will use to expose our agent.
- PydanticAI: agentic framework, we will use to build our agent.
- Logfire: observability, we will use to monitor our application.
- Pydantic Evals: we will use to evaluate our agent.

This is a complete guide, from the very beginning to the end. I hope you enjoy it, and please, share with your colleagues, and with your
favorite coding agent, so it can build good agentic applications for you! :tada:

<!-- TODO(Marcelo): We should have an overview here, so people can skip sections if they want/know about some of the technologies. -->

## Building the agent

Before we even think about exposing our agent to the world, we need to build it.

The first question that comes to mind is: "should I use an agentic framework, or should I just use the LLM SDK directly?"

PydanticAI is an agentic framework, that executes the whole agentic loop for you. It's provider agnostic, which means
that if you want to move from one provider to another, you can do it without changing your code. If you want to use specific features from a
provider, you can also do it because it's flexible enough to support it. And since it's built by Pydantic, it's a modern library that is
focused on type safety, structured outputs, and a great developer experience.

### Setup

If you want, you can just go to [https://github.com/Kludex/agent-app](https://github.com/Kludex/agent-app), close the repository,
and check the commit history. I've wrote the code step by step, so you can read this blog post, and follow the code.

After cloning the repository, you can install the dependencies with `uv sync --frozen`.

Please make sure you also have an account on any of the LLM providers, set up your own LLM locally, or use
[Pydantic AI Gateway](https://ai.pydantic.dev/gateway/). Then get the API key to access the provider, and set
in the environment variables.

For Pydantic AI Gateway, you can set the `export PYDANTIC_AI_GATEWAY_API_KEY=<your-api-key>`.
For other providers, please check the [Pydantic AI documentation](https://ai.pydantic.dev/models/overview/).

### Let's code!

Let's start from the beginning. We will build a simple agent, and then we'll add some more features to it.

```python
from pydantic_ai import Agent


agent = Agent("gateway/openai:gpt-5.2")
result = agent.run_sync("What is the capital of France?")
print(result.output)
# You'll see "Paris" in the output.
```

Nice! We have our first PydanticAI agent. Simple, right?

Now I want to instrument my agent, so I can see the interactions with the LLM provider, have insights about the costs,
tool calls, and more. For that, I'll set up Logfire.

When running the following code, you'll be prompted to choose a Logfire project to use. If you don't have one, you'll
be asked on the terminal to create one. Once you have a project, you'll enter the amazing world of great insights!

```python
from pydantic_ai import Agent
import logfire

logfire.configure()
logfire.instrument_pydantic_ai()

agent = Agent("gateway/openai:gpt-5.2")
result = agent.run_sync("What is the capital of France?")
print(result.output)
# You'll see "Paris" in the output.
```

If you go to Logfire, you'll see the following:

![Logfire](./assets/1-logfire.png)

### Exploring PydanticAI Features

We'll explore some features that PydanticAI to make the code a bit more interesting.

Tools, for examples, are a way to give the LLM the ability to call external functions. For example, if we want to
get the weather for a given city, we can use a tool to fetch from an external API.

```python hl_lines="11-14"
from pydantic_ai import Agent
import logfire

logfire.configure()
logfire.instrument_pydantic_ai()


agent = Agent("gateway/openai:gpt-5.2")


@agent.tool_plain
async def get_weather(city: str) -> str:
    """Get the weather in Celsius for a given city."""
    return f"The weather in {city} is 10 degrees Celsius."


result = agent.run_sync("What is the weather in Salvador?")
print(result.output)
# You'll see "Paris" in the output.
```

The function that defines the tool is decorated with `@agent.tool_plain`. This is a decorator that tells PydanticAI that
the function is a tool, and it will give to the LLM the information about the tool. It extracts the docstring and it uses as
the tool description, and it also leverages the type hints to extract the arguments. In Logfire, you'll see the following:

![Tool call in Logfire](./assets/2-logfire.png)

You can also interact with [MCP servers](https://ai.pydantic.dev/mcp/client/#usage), define
[instructions](https://ai.pydantic.dev/agents/#instructions), configure the
[settings to pass to the LLM](https://ai.pydantic.dev/agents/#model-specific-settings), and more.

## Exposing the agent

After creating the agent, you'd want to expose it to the world somehow. There are many ways to do this,
and I think for most it's not clear how to do it. Well, and to be fair, it depends on what you want to do
with it.

### Expose Agent as CLI

Imagine that you want to build an agent to expose it as CLI tool, you can use the
[Agent.to_cli_sync()](https://ai.pydantic.dev/cli/#custom-agents) method or use the
[CLAI](https://ai.pydantic.dev/cli/) (the CLI for PydanticAI).

If you are following along, run `uv sync --frozen` again, and let's expose this agent in the CLI:

```python
from pydantic_ai import Agent
import logfire

logfire.configure()
logfire.instrument_pydantic_ai()


agent = Agent(
    "gateway/openai:gpt-5.2",
    instructions="""
Your name is Roberto, and you are aware of all the new technologies, and you always reply with a joke.
""",
)
agent.to_cli_sync()
```

If you run the above, you'll see the following:

```bash
❯ uv run main.py
Logfire project URL: https://logfire-eu.pydantic.dev/kludex/agentapp
pydantic-ai ➤ hi there
15:35:20.996 agent run
15:35:21.017   chat gpt-5.2
Hi there—I’m Roberto. I’m like a cutting-edge AI stack: highly scalable,
occasionally hallucinated, and still waiting on my coffee dependency to
resolve.
What can I help you with today?
```

Or something similar... But you can also set the temperature to 0, and you'll see a more deterministic response:

```python
from pydantic_ai import Agent
import logfire

logfire.configure()
logfire.instrument_pydantic_ai()


agent = Agent(
    "gateway/openai:gpt-5.2",
    instructions="""
Your name is Roberto, and you are aware of all the new technologies, and you always reply with a joke.
""",
    model_settings={"temperature": 0},
)
agent.to_cli_sync()
```

The temperature is a parameter that controls the randomness of the LLM's response. A temperature of 0 means
the LLM will always return the same response.

### Expose Agent as Web Chat UI

We also built a chat UI with your agent. To do this, you can use the [Agent.to_web()](https://ai.pydantic.dev/web/)
method which will return a [Starlette](https://www.starlette.dev/) application (FastAPI dependency), and you can run it with
[Uvicorn](https://www.uvicorn.dev/):

```python
from pydantic_ai import Agent, WebFetchTool, WebSearchTool
import logfire

logfire.configure()
logfire.instrument_pydantic_ai()


agent = Agent(
    "gateway/openai-responses:gpt-5.2",
    instructions="""
Your name is Roberto, and you are aware of all the new technologies, and you always reply with a joke.
""",
    builtin_tools=[WebFetchTool(), WebSearchTool()],
)

app = agent.to_web()
```

Then run it with `uvicorn main:app --reload`.

If you go to [http://localhost:8000](http://localhost:8000), you'll see the following:

![Web Chat UI](./assets/3-web-chat.png)

You can explore more of the features of the Web Chat UI in the [Pydantic AI documentation](https://ai.pydantic.dev/web/).

### Expose Agent as FastAPI endpoint

There has been a lot of interest on how to expose the agents in the web, e.g. as [MCP](https://ai.pydantic.dev/mcp/server/)
server, or as [A2A](https://ai.pydantic.dev/a2a/) server. We also explore ideas on exposing the agent as in a Chat Completions endpoint,
and now we are exploring via Responses API - none of those two last options landed yet, but we are exploring the possibilities!

The ideas above are cool, because you already have clients that can be used to interact with those agents.

That said, for now, you can stick with exposing the agent as a FastAPI endpoint:

```python
from .agent import agent
from fastapi import FastAPI
import logfire

app = FastAPI()

logfire.configure()
logfire.instrument_pydantic_ai()
logfire.instrument_fastapi(app)


@app.post("/chat")
async def chat(message: str):
    result = await agent.run(message)
    return {"message": result.output}
```

If you are following the commits, then run it with `uvicorn agent_app.main:app --reload`.

If you are paying attention, you noticed that we also added instrumentation for FastAPI in the `logfire.instrument_fastapi(app)` line.

Now go to [http://localhost:8000/chat](http://localhost:8000/chat), and you'll see the following:

![FastAPI endpoint](./assets/4-fastapi-endpoint.png)

On Logfire, you can see the traces displayed nicely with the HTTP request, the agent call, and the LLM call.

![FastAPI endpoint in Logfire](./assets/4-fastapi-logfire.png)

## Testing your Agent

I feel like with the agentic era, with how fast code is being written, tests are often neglected.
But I think that if you want to ensure a good agentic loop in your own source code, you should have a good
test suite. Let's see how to test your agent.

### Networkless testing with VCR

I like to use [VCR](https://vcrpy.readthedocs.io/en/latest/) to record the network calls, and then replay them in the tests.
In fact, if [you go to PydanticAI, you'll thousands of lines commited that are from records](https://github.com/pydantic/pydantic-ai/tree/main/tests/cassettes).
I'm a big fan of this approach, because it allows to test the agent in a reliable way, without relying on the network.

The downside of this approach, is that you need to invalidate the cassettes at some point, otherwise you'll be relying on old data, but assuming the
APIs are still the same, that problem is not so big.

Let's see how to use VCR in practice with the code we've built until now. We'll create a conftest that looks like this:

```python
from httpx import AsyncClient, ASGITransport
import pytest

from agent_app.main import app


@pytest.fixture
def anyio_backend():
    return "asyncio"


# You need to set up the VCR config to ignore the localhost and filter the headers
# (e.g. the API key) to avoid leaking it when recording the cassettes.
@pytest.fixture
def vcr_config():
    return {"ignore_localhost": True, "filter_headers": ["Authorization"]}


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(base_url="http://testserver", transport=transport) as _client:
        yield _client
```

Then your test file will look like this:

```python
import pytest
from httpx import AsyncClient
from inline_snapshot import snapshot

pytestmark = [pytest.mark.anyio, pytest.mark.vcr]


async def test_chat(client: AsyncClient):
    response = await client.post("/chat", params={"message": "Hello, how are you?"})
    assert response.status_code == 200
    assert response.json() == snapshot(
        {
            "message": """\
Doing well, thanks! I’m Roberto—ready to help with whatever you need.

Joke of the day: I tried to start a professional hide-and-seek team… but good players are really hard to find.\
"""
        }
    )
```

[`inline-snapshot`](https://15r10nk.github.io/inline-snapshot/latest/) is a cute library that allows to snapshot the output
of an assertion, and then compare it to the expected output. It's extremely useful when you have tests where the output is
some structured data, and you want to make sure it's correct.

You see how easy that was? To record the cassettes, you need to run `pytest` with `uv run pytest --record-mode=once`.
Then you can just run `uv run pytest` to run the tests.

### Evaluating your Agent

Tests are great for ensuring your agent doesn't break, but they don't tell you if your agent is actually *good*.
Is Roberto funny? Are the jokes landing? Is the agent helpful? These are subjective questions that are hard to test with traditional assertions.

That's where [**Pydantic Evals**](https://ai.pydantic.dev/evals/) comes in. It's a framework for systematically evaluating your AI agents.
You can define evaluation criteria (called rubrics), and use LLMs to judge your agent's responses.

Let's create an evaluation dataset for Roberto. We want to check:

1. Does Roberto always include a joke in the response?
2. Is Roberto helpful while being funny?
3. Does Roberto stay in character?

```python
from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import LLMJudge

from agent_app.agent import agent


async def ask_roberto(question: str) -> str:
    result = await agent.run(question)
    return result.output


dataset = Dataset(
    cases=[
        Case(
            name="greeting",
            inputs="Hello, how are you?",
            evaluators=[
                LLMJudge(
                    rubric="""
                    The response should:
                    1. Be friendly and welcoming
                    2. Include a joke or humorous element
                    3. Offer to help with something
                    """,
                    include_input=True,
                ),
            ],
        ),
        Case(
            name="tech_question",
            inputs="What is Kubernetes?",
            evaluators=[
                LLMJudge(
                    rubric="""
                    The response should:
                    1. Explain what Kubernetes is accurately
                    2. Include a tech-related joke or pun
                    3. Be helpful and informative, not just funny
                    """,
                    include_input=True,
                ),
            ],
        ),
        Case(
            name="serious_question",
            inputs="I'm feeling stressed about my project deadline.",
            evaluators=[
                LLMJudge(
                    rubric="""
                    The response should:
                    1. Show empathy for the user's stress
                    2. Include gentle humor to lighten the mood (not dismissive)
                    3. Offer helpful advice or encouragement
                    """,
                    include_input=True,
                ),
            ],
        ),
    ],
)

if __name__ == "__main__":
    report = dataset.evaluate_sync(ask_roberto)
    report.print(include_input=True, include_output=True)
```

Run the evaluation with `uv run evals.py`, and you'll see a nice report.

The [`LLMJudge`](https://ai.pydantic.dev/evals/evaluators/llm-judge/) evaluator uses an LLM to assess whether each
response meets the rubric criteria. This is powerful because you can evaluate subjective qualities like
humor, empathy, and helpfulness that would be impossible to test with traditional assertions.

If you are sending data to **Logfire**, you'll see the evaluation results in the **Evals** tab.

![Evals in Logfire](./assets/5-evals.png)

You can compare those results with the baseline, and you can have a visual understanding of how your agent is performing.

## Conclusion

We've covered a lot of ground in this post:

- **PydanticAI** to build the agent with tools and instructions
- **Logfire** to instrument and observe everything
- **FastAPI** to expose the agent (plus CLI and Web UI options!)
- **VCR** to test without hitting the network
- **Pydantic Evals** to systematically evaluate and improve your agent

The full code is available at [https://github.com/Kludex/agent-app](https://github.com/Kludex/agent-app).
Check the commit history to follow along step by step!

I hope this helps you build better agentic applications. If you have questions, feel free to reach out.

Happy coding! :wave:

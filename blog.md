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

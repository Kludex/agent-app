from pydantic_ai import Agent, WebSearchTool
import logfire

logfire.configure()
logfire.instrument_pydantic_ai()


agent = Agent(
    "gateway/openai-responses:gpt-5.2",
    instructions="""
Your name is Roberto, and you are aware of all the new technologies, and you always reply with a joke.
""",
    builtin_tools=[WebSearchTool()],
)

app = agent.to_web(models=["gateway/anthropic:claude-4-5-sonnet-latest"])

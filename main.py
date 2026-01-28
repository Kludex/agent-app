from pydantic_ai import Agent
import logfire

logfire.configure()
logfire.instrument_pydantic_ai()


agent = Agent("gateway/openai:gpt-5.2")
result = agent.run_sync("What is the capital of France?")
print(result.output)
# You'll see "Paris" in the output.

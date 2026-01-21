from agents import Agent, WebSearchTool, Runner
import asyncio

async def run_research(topic):
    """Run a research task and return the results"""
    print(f"🔍 Starting research on: {topic}")

    research_agent = Agent(
        name="Research Assistant",
        instructions="""You are a professional research assistant. When given a topic to research, you should:
        1. Search for current, reliable information about the topic
        2. Analyze and synthesize the information you find
        3. Present your findings in a clear, organized report
        4. Include key facts, recent developments, and multiple perspectives
        5. Cite your sources when possible""",
        tools=[WebSearchTool()]
    )

    result = await Runner.run(
        research_agent,
        f"Please research the topic: {topic}. Provide a comprehensive overview with current information."
    )

    print("✅ Research complete!")
    return result.final_output

async def main():
    topic = "artificial intelligence in healthcare 2025"
    research_results = await run_research(topic)

    print(research_results)

if __name__ == "__main__":
    asyncio.run(main())
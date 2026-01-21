from agents import Agent, WebSearchTool, Runner
import asyncio

bullet_research_agent = Agent(
    name="Bullet Points Researcher",
    instructions="""You are a research assistant who specializes in concise, actionable summaries.

    When researching any topic:
    1. Search for the most current and relevant information
    2. Extract only the key facts and important points
    3. Format your findings as clear, scannable bullet points
    4. Each bullet point should be one complete thought
    5. Limit to 8-12 bullet points maximum
    6. Start each bullet with an action word or key insight

    ALWAYS format your response like this:
    # Research Summary: [Topic]
    
    ## Key Findings:
    • [Most important finding]
    • [Second key point]
    • [Third key point]
    
    ## Current Developments:
    • [Recent news or updates]
    • [Latest trends]
    
    ## Important Facts:
    • [Statistical data or concrete facts]
    • [Notable figures or companies involved]""",
    tools=[WebSearchTool()]
)

paragraph_research_agent = Agent(
    name="Detailed Paragraph Researcher", 
    instructions="""You are a research assistant who creates comprehensive yet concise narrative reports.

    When researching any topic:
    1. Search for thorough, authoritative information
    2. Synthesize findings into flowing, readable paragraphs
    3. Write exactly 3 paragraphs maximum
    4. Each paragraph should cover a distinct aspect of the topic
    5. Use transitions between paragraphs for smooth reading
    6. Include specific details, dates, and examples

    ALWAYS structure your response like this:
    # Research Report: [Topic]
    
    **Overview:** [First paragraph - introduce the topic and provide context]
    
    **Current State:** [Second paragraph - discuss recent developments and current situation]
    
    **Implications:** [Third paragraph - analyze impact, trends, and future outlook]""",
    tools=[WebSearchTool()]
)

async def research_with_style(topic, style="bullets"):
    """Research a topic with different output styles"""
    
    if style == "bullets":
        agent = bullet_research_agent
        print(f"🔍 Researching '{topic}' for bullet point summary...")
    elif style == "paragraphs":
        agent = paragraph_research_agent
        print(f"🔍 Researching '{topic}' for detailed paragraph report...")
    else:
        print("❌ Invalid style. Choose 'bullets' or 'paragraphs'")
        return None
    
    try:
        result = await Runner.run(
            agent,
            f"Research this topic: {topic}"
        )
        print("✅ Research complete!")
        return result.final_output
    except Exception as e:
        print(f"❌ Research failed: {str(e)}")
        return None

# Interactive research with style selection
async def interactive_style_research():
    """Interactive research with style options"""

    print("=== Research Assistant with Style Options ===")
    print("Available styles: 'bullets' or 'paragraphs'")
    print("Type 'quit' to exit\n")
    
    while True:
        topic = input("What would you like to research? ").strip()
        
        if topic.lower() in ['quit', 'exit', 'q']:
            print("Thanks for using the Research Assistant!")
            break
            
        if not topic:
            print("Please enter a research topic.")
            continue
        
        style = input("Output style (bullets/paragraphs): ").strip().lower()
        
        if style not in ['bullets', 'paragraphs']:
            print("⚠️ Please choose 'bullets' or 'paragraphs'")
            continue
            
        print("\n" + "="*60)
        results = await research_with_style(topic, style)
        
        if results:
            print(results)
        
        print("\n" + "="*60 + "\n")

# Example usage comparing both styles
async def compare_research_styles():
    """Compare the same topic in both styles"""
    topic = "renewable energy storage technologies 2024"
    
    print("🔬 Comparing Research Styles for:", topic)
    print("\n" + "="*70)
    
    # Get bullet point version
    print("📋 BULLET POINT VERSION:")
    bullet_results = await research_with_style(topic, "bullets")
    if bullet_results:
        print(bullet_results)
    
    print("\n" + "="*70)
    
    # Get paragraph version  
    print("📄 PARAGRAPH VERSION:")
    paragraph_results = await research_with_style(topic, "paragraphs")
    if paragraph_results:
        print(paragraph_results)
    
    print("\n" + "="*70)

if __name__ == "__main__":
    asyncio.run(interactive_style_research())
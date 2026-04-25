import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type
from langchain_community.tools import DuckDuckGoSearchRun

# Load environment variables
load_dotenv()

# --------------------------------------------------
# 1. Wrap the Search Tool for CrewAI
# --------------------------------------------------

class SearchToolInput(BaseModel):
    """Input schema for the search tool."""
    query: str = Field(..., description="The search query to look up on the internet.")

class InternetSearchTool(BaseTool):
    name: str = "Internet Search Tool"
    description: str = "Search the web for recent news, articles, and information on a given topic."
    args_schema: Type[BaseModel] = SearchToolInput

    def _run(self, query: str) -> str:
        # Instantiate and run the LangChain DuckDuckGo tool
        search = DuckDuckGoSearchRun()
        return search.invoke(query)

# Initialize our new custom tool
search_tool = InternetSearchTool()

# --------------------------------------------------
# 2. Define the Agents 
# --------------------------------------------------

scraper_agent = Agent(
    role="Senior Market Researcher",
    goal="Gather the most recent and relevant news, product updates, and market positioning for a target company.",
    backstory="You are a meticulous researcher who excels at finding hidden market signals and summarizing complex news into digestible facts.",
    verbose=True,
    allow_delegation=False,
    tools=[search_tool],
    llm="gpt-4o-mini" # Passed as a string to fix validation
)

analyst_agent = Agent(
    role="Strategic Business Analyst",
    goal="Analyze the raw data provided by the researcher and identify key strengths, weaknesses, and strategic moves of the target company.",
    backstory="You are a veteran consultant who has advised Fortune 500 companies. You excel at reading between the lines of press releases and identifying true market threats.",
    verbose=True,
    allow_delegation=False,
    llm="gpt-4o-mini"
)

editor_agent = Agent(
    role="Executive Report Editor",
    goal="Format the analyst's findings into a clean, professional, and highly readable Markdown report suitable for C-level executives.",
    backstory="You are a strict editor who values brevity, clarity, and excellent formatting. You ensure all reports look professional and are easy to scan.",
    verbose=True,
    allow_delegation=False,
    llm="gpt-4o-mini"
)

# --------------------------------------------------
# 3. Define the Tasks
# --------------------------------------------------

def create_tasks(target_company):
    research_task = Task(
        description=f"Search the web for the latest news, product launches, and market updates regarding {target_company}. Focus on the last 6 months. Compile a comprehensive list of raw facts.",
        expected_output="A detailed bulleted list of recent news, financial moves, and product updates regarding the target company.",
        agent=scraper_agent
    )

    analysis_task = Task(
        description=f"Review the facts gathered about {target_company}. Identify 3 major strengths, 2 potential weaknesses/risks, and 1 strategic recommendation for a competitor facing them.",
        expected_output="An analytical summary detailing strengths, weaknesses, and a strategic recommendation based on the research data.",
        agent=analyst_agent
    )

    editing_task = Task(
        description="Take the analytical summary and format it into a professional Markdown report. Use clear H1 and H2 headings, bullet points, and bold text for emphasis.",
        expected_output="A polished, executive-ready Markdown file containing the final competitor analysis.",
        agent=editor_agent,
        output_file=f"{target_company}_Competitor_Analysis.md"
    )
    
    return [research_task, analysis_task, editing_task]

# --------------------------------------------------
# 4. Assemble and Run the Crew
# --------------------------------------------------

if __name__ == "__main__":
    company_to_analyze = input("Enter the name of the company you want to analyze: ")
    
    print(f"\n🚀 Initiating Agentic Workflow for {company_to_analyze}...\n")
    
    tasks = create_tasks(company_to_analyze)
    
    analysis_crew = Crew(
        agents=[scraper_agent, analyst_agent, editor_agent],
        tasks=tasks,
        process=Process.sequential, 
        verbose=True
    )

    result = analysis_crew.kickoff()
    
    print("\n==================================================")
    print("✅ WORKFLOW COMPLETE. REPORT GENERATED.")
    print("==================================================\n")
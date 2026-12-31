import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool

load_dotenv()

def run_content_crew(topic: str):
    groq_key = os.getenv("GROQ_API_KEY")
    serper_key = os.getenv("SERPER_API_KEY")
    if not groq_key:
        raise ValueError("GROQ_API_KEY is missing in .env")
    if not serper_key:
        raise ValueError("SERPER_API_KEY is missing in .env")

    llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=groq_key
    )
    search_tool = SerperDevTool()

    researcher = Agent(
        role="Research Agent",
        goal="Research the requested topic using credible online sources and identify key findings.",
        backstory="You are a careful research analyst. Never invent sources or facts.",
        tools=[search_tool], llm=llm, verbose=True
    )
    strategist = Agent(
        role="Content Strategist",
        goal="Turn research into a logical outline for a defined audience.",
        backstory="You are an editorial strategist who organizes complex topics clearly.",
        llm=llm, verbose=True
    )
    writer = Agent(
        role="Content Writer",
        goal="Write a useful, structured article based on the research and outline.",
        backstory="You write clear, engaging and evidence-aware articles.",
        llm=llm, verbose=True
    )
    editor = Agent(
        role="Editor and Fact-Checker",
        goal="Improve clarity and grammar and flag claims not supported by research.",
        backstory="You are a strict editor who does not present unverified claims as facts.",
        llm=llm, verbose=True
    )
    seo = Agent(
        role="SEO Specialist",
        goal="Prepare SEO metadata and useful search-friendly headings.",
        backstory="You optimize articles without keyword stuffing or misleading titles.",
        llm=llm, verbose=True
    )

    research_task = Task(
        description="Research the topic: {topic}. Gather key findings, context and source URLs. Do not fabricate citations.",
        expected_output="Research brief with key findings, source URLs and any limitations.",
        agent=researcher
    )
    strategy_task = Task(
        description="Using the research, define the target audience and create a detailed article outline for {topic}.",
        expected_output="Target audience, article objective and section-by-section outline.",
        agent=strategist
    )
    writing_task = Task(
        description="Write a complete article about {topic} using the research and outline. Include an introduction and conclusion.",
        expected_output="Well-structured article in Markdown with clear headings.",
        agent=writer
    )
    editing_task = Task(
        description="Edit the article for grammar, clarity, consistency and factual support. Flag claims that research does not verify.",
        expected_output="Final edited article and a short fact-check note listing unverifiable claims.",
        agent=editor
    )
    seo_task = Task(
        description="For the final edited article about {topic}, create an SEO title, meta description, 5-10 keywords and suggested headings.",
        expected_output="SEO title, meta description, keywords and suggested headings.",
        agent=seo
    )

    crew = Crew(
        agents=[researcher, strategist, writer, editor, seo],
        tasks=[research_task, strategy_task, writing_task, editing_task, seo_task],
        process=Process.sequential,
        verbose=True
    )
    return crew.kickoff(inputs={"topic": topic})

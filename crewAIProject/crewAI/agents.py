from crewai import Agent
from crewai_tools import YoutubeChannelSearchTool
from langchain_groq import ChatGroq

import os
from dotenv import load_dotenv

load_dotenv()


def get_groq_llm(model: str = "llama-3.3-70b-versatile") -> ChatGroq:
    """Returns a Groq-backed LLM instance."""
    return ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model=model,
    )


def build_agents(yt_tool: YoutubeChannelSearchTool, groq_model: str = "llama-3.3-70b-versatile"):
    """
    Builds and returns the researcher and writer agents configured with Groq.

    Args:
        yt_tool: An initialized YoutubeChannelSearchTool instance.
        groq_model: Groq model name to use. Defaults to llama-3.3-70b-versatile.

    Returns:
        Tuple of (blog_researcher, blog_writer)
    """
    llm = get_groq_llm(groq_model)

    blog_researcher = Agent(
        role="Blog Researcher from Youtube Videos",
        goal="Get the relevant video transcription for the topic {topic} from the provided YouTube channel",
        verbose=True,
        memory=True,
        backstory=(
            "Expert in understanding videos in AI, Data Science, Machine Learning, "
            "and Generative AI — providing insightful summaries and analysis."
        ),
        tools=[yt_tool],
        llm=llm,
        allow_delegation=False,
    )

    blog_writer = Agent(
        role="Blog Writer",
        goal="Narrate compelling tech stories about the video {topic} from YouTube",
        verbose=True,
        memory=True,
        backstory=(
            "With a flair for simplifying complex topics, you craft engaging narratives "
            "that captivate and educate, bringing new discoveries to light in an accessible manner."
        ),
        tools=[yt_tool],
        llm=llm,
        allow_delegation=False,
    )

    return blog_researcher, blog_writer

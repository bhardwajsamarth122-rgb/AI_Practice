from crewai import Crew, Process
from tools import get_yt_tool
from agents import build_agents
from tasks import build_tasks

def run_crew(
    topic: str,
    youtube_channel_handle:  str,
    groq_model: str = "llama-3.3-70b-versatile",
    output_file: str = "new-blog-post.md",
) -> str:
    """
    Runs the full crewAI pipeline for a given topic and YouTube channel.

    Args:
        topic: The topic/title to research ans write about.
        youtube_channel_handle: YouTube channel handle (e.g. '@krishnaik06').
        groq_model: The Groq model to use.
        output_file: Path where the generated blog post will be saved.

    Returns:
        The result string from  the crew run.
    """

    yt_tool = get_yt_tool(youtube_channel_handle)
    blog_researcher, blog_writer = build_agents(yt_tool, groq_model)
    research_task, write_task = build_tasks(blog_researcher, blog_writer, yt_tool, output_file)

    crew = Crew(
        agents=[blog_researcher, blog_writer],
        tasks=[research_task, write_task],
        process=Process.sequential,
        memory=True,
        cache=True,
        max_rpm=100,
        share_crew=True,
    )

    result = crew.kickoff(inputs={"topic": topic})
    return result

# ── CLI entry point ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="YouTube → Blog CrewAI pipeline")
    parser.add_argument("--topic", required=True, help="Topic to research")
    parser.add_argument(
        "--channel",
        default="@krishnaik06",
        help="YouTube channel handle (default: @krishnaik06)",
    )
    parser.add_argument(
        "--model",
        default="llama-3.3-70b-versatile",
        help="Groq model name",
    )
    parser.add_argument(
        "--output",
        default="new-blog-post.md",
        help="Output markdown file path",
    )
    args = parser.parse_args()

    print(f"\n🚀 Starting crew for topic: '{args.topic}' on channel: {args.channel}\n")
    result = run_crew(
        topic=args.topic,
        youtube_channel_handle=args.channel,
        groq_model=args.model,
        output_file=args.output,
    )
    print("\n✅ Done!\n")
    print(result)



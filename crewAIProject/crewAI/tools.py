from youtube_transcript_api import YouTubeTranscriptApi
import re

def get_channel_transcript(video_id: str):
    transcript = YouTubeTranscriptApi.get_transcript(video_id)

    text = " ".join([item["text"] for item in transcript])

    return text
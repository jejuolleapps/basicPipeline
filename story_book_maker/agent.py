"""Story Book Maker - Basic Pipeline.

두 에이전트가 Agent State 를 공유하며 순차적으로 동작:

1) StoryWriterAgent: 테마 → 5페이지 동화 (state["story_writer_output"] 저장)
2) IllustratorAgent: state 에서 읽어 각 페이지 이미지 생성 (Artifact 저장)
"""

from google.adk.agents import SequentialAgent

from .sub_agents.story_writer.agent import story_writer_agent
from .sub_agents.illustrator.agent import illustrator_agent


root_agent = SequentialAgent(
    name="StoryBookMakerPipeline",
    description="테마를 받아 5페이지 동화를 쓰고 이미지를 생성하는 파이프라인",
    sub_agents=[story_writer_agent, illustrator_agent],
)

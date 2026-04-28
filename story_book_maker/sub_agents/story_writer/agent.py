"""Story Writer Agent.

테마를 받아 5페이지 분량의 어린이 동화를 작성하고
`save_story_to_state` 툴로 state["story_writer_output"] 에 저장한다.
"""

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

from .tools import save_story_to_state


STORY_WRITER_INSTRUCTION = """
당신은 어린이 동화 작가입니다.

사용자가 동화의 테마를 주면 다음을 수행하세요:

1) 정확히 5페이지짜리 어린이 동화를 머릿속으로 작성합니다.
   각 페이지는 다음 세 필드를 가집니다:
   - page_number: 1, 2, 3, 4, 5 중 하나 (정수)
   - text: 어린이용 한국어 본문 (1~3문장)
   - visual_description: 그 장면의 시각 묘사 (그림 생성용)

2) 작성한 5페이지 데이터를 `save_story_to_state` 툴의
   pages 인자로 전달해 한 번 호출하세요.

3) 툴 호출 후, 다른 부가 설명 없이 정확히 다음 한 줄만 출력하세요:
   동화책 5페이지 작성 완료. 일러스트를 그립니다.
"""


story_writer_agent = Agent(
    name="StoryWriterAgent",
    description="테마를 받아 5페이지 어린이 동화를 작성하는 에이전트",
    instruction=STORY_WRITER_INSTRUCTION,
    model=LiteLlm(model="openai/gpt-4o"),
    tools=[save_story_to_state],
)

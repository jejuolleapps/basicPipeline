"""Illustrator Agent.

state 에 저장된 story_writer_output 을 읽어 각 페이지의 이미지를 생성한다.
"""

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

from .tools import generate_page_images


ILLUSTRATOR_INSTRUCTION = """
당신은 어린이 동화책 일러스트레이터입니다.

1) state["story_writer_output"] 의 동화 데이터를 사용해
   즉시 `generate_page_images` 툴을 한 번 호출하세요.
   (툴이 모든 페이지 이미지를 생성해 Artifact 로 저장합니다)

2) 툴 호출 후, state["story_writer_output"].pages 의 각 페이지마다
   다음 형식으로 5페이지를 모두 출력하세요.

[형식 예시 - page_number / text / visual_description 자리에 실제 값을 넣어 출력]

Page 1:
Text: "그 페이지의 text 값"
Visual: "그 페이지의 visual_description 값"
Image: [생성된 이미지가 Artifact로 저장됨: page_1_image.png]

Page 2:
Text: "그 페이지의 text 값"
Visual: "그 페이지의 visual_description 값"
Image: [생성된 이미지가 Artifact로 저장됨: page_2_image.png]

(이런 식으로 Page 5 까지)

각 페이지 사이는 빈 줄 한 줄로 구분하세요.
다른 인사말이나 부가 설명은 붙이지 마세요.
"""


illustrator_agent = Agent(
    name="IllustratorAgent",
    description="state 의 동화 데이터를 읽어 페이지별 이미지를 생성하는 에이전트",
    instruction=ILLUSTRATOR_INSTRUCTION,
    model=LiteLlm(model="openai/gpt-4o"),
    tools=[generate_page_images],
    output_key="illustrator_output",
)

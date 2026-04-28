"""Story Writer Agent 의 툴.

5페이지 동화 데이터를 state["story_writer_output"] 에 저장한다.
"""

from google.adk.tools.tool_context import ToolContext


async def save_story_to_state(
    pages: list[dict],
    tool_context: ToolContext,
) -> dict:
    """5페이지 동화를 state 에 저장한다.

    Args:
        pages: 5개 페이지의 리스트. 각 페이지는 다음 필드를 가짐:
            - page_number: int (1~5)
            - text: str (한국어 본문 1~3문장)
            - visual_description: str (그림 시각 묘사)
    """
    tool_context.state["story_writer_output"] = {"pages": pages}
    return {
        "saved": True,
        "total_pages": len(pages),
    }

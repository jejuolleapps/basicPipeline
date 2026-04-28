"""Illustrator Agent 의 이미지 생성 툴.

state["story_writer_output"] 의 visual_description 들을 읽어
각 페이지의 일러스트를 생성하고 ADK Artifact 로 저장한다.
"""

import base64

from google.adk.tools.tool_context import ToolContext
from google.genai import types
from openai import OpenAI


_client = OpenAI()


async def generate_page_images(tool_context: ToolContext) -> dict:
    """state 의 동화 페이지마다 이미지를 생성하여 Artifact 로 저장한다.

    이전 실행의 페이지 이미지가 남아 있으면 새 버전으로 덮어써서
    항상 최신 동화의 이미지가 보이도록 한다.
    """

    cleared_previous = []
    try:
        existing = await tool_context.list_artifacts()
        cleared_previous = [
            name for name in existing
            if name.startswith("page_") and name.endswith("_image.png")
        ]
    except Exception:
        cleared_previous = []

    story = tool_context.state.get("story_writer_output")
    if hasattr(story, "model_dump"):
        story = story.model_dump()

    pages = story.get("pages", [])
    generated = []

    for page in pages:
        page_number = page.get("page_number")
        visual_description = page.get("visual_description", "")
        filename = f"page_{page_number}_image.png"

        response = _client.images.generate(
            model="gpt-image-1",
            prompt=visual_description,
            n=1,
            size="1024x1024",
            quality="low",
            output_format="png",
        )

        image_bytes = base64.b64decode(response.data[0].b64_json)
        artifact = types.Part(
            inline_data=types.Blob(
                mime_type="image/png",
                data=image_bytes,
            )
        )
        await tool_context.save_artifact(filename=filename, artifact=artifact)

        generated.append({"page_number": page_number, "filename": filename})

    return {
        "cleared_previous": cleared_previous,
        "total_pages": len(pages),
        "generated_images": generated,
    }

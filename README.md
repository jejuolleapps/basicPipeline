# Story Book Maker - Basic Pipeline

Google ADK 로 만든 어린이 동화책 메이커.
두 에이전트가 **Agent State** 를 통해 데이터를 공유한다.

## 구성

```
사용자 (테마)
    │
    ▼
StoryWriterAgent
  - 5페이지 동화 작성
  - state["story_writer_output"] 에 저장
    │
    ▼
IllustratorAgent
  - state["story_writer_output"] 읽기
  - 페이지별 이미지 생성 → Artifact 저장
```

## 실행

```bash
cd basicPipeline
uv sync
uv run adk web
```

브라우저에서 `http://127.0.0.1:8000` 접속 →
`story_book_maker` 선택 → 테마 입력.

예: `용감한 토끼 베니의 보라색 하늘 모험`

## 결과 확인

- **Events 탭**: 두 에이전트 실행 과정
- **State 탭**: `story_writer_output` JSON
- **Artifacts 탭**: `page_1_image.png` ~ `page_5_image.png`

## 폴더 구조

```
basicPipeline/
├── pyproject.toml
├── .env                      # OPENAI_API_KEY
└── story_book_maker/
    ├── agent.py              # SequentialAgent (root)
    └── sub_agents/
        ├── story_writer/
        │   └── agent.py      # 5페이지 동화, output_schema
        └── illustrator/
            ├── agent.py      # 이미지 생성 툴 호출
            └── tools.py      # OpenAI 이미지 생성 + Artifact 저장
```

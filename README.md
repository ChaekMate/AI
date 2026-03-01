# AI
AI 모델 관련 레포지토리입니다.

## Unified AI Module
추천/비교/토론/큐레이터 코멘트를 공통 인터페이스로 다루는 모듈이 추가되었습니다.

- 경로: `unified`
- 구성:
  - `models.py`: 기능별 요청/응답 데이터 구조
  - `prompts.py`: 기능별 프롬프트 템플릿
  - `gateway.py`: Gemini/Claude/OpenAI 게이트웨이 + 기능별 라우팅 설정
  - `service.py`: `UnifiedAIService` 통합 오케스트레이션 + fallback

### Feature Routing (Default)
- `recommend` -> `gemini` (`models/gemini-2.5-flash`)
- `compare` -> `claude` (`claude-3-5-haiku-20241022`)
- `discuss` -> `claude` (`claude-3-5-haiku-20241022`, optional `web_search_20250305`)
- `curator` -> `gemini` (`models/gemini-2.5-flash-lite`)

환경변수로 task/provider/model을 오버라이드할 수 있습니다.
- provider: `CHAEKMATE_AI_<TASK>_PROVIDER` (`gemini|claude|openai`)
- model: `CHAEKMATE_AI_<TASK>_MODEL`
- 예: `CHAEKMATE_AI_COMPARE_PROVIDER=claude`

### Quick Start
```python
from unified import BookCandidate, RecommendRequest, UnifiedAIService

service = UnifiedAIService()
result = service.recommend(
    RecommendRequest(
        user_message="업무 집중력 높이는 책 추천",
        profile_summary="업무/성장 선호",
        candidates=[
            BookCandidate(id=1, title="딥 워크", author="칼 뉴포트", theme="work"),
            BookCandidate(id=2, title="아토믹 해빗", author="제임스 클리어", theme="goals"),
        ],
        top_k=1,
    )
)
print(result.recommended_ids, result.reasons)
```

### Smoke Test
```bash
python3 -m unified.test_unified_service
```

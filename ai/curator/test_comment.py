# AI/ai/curator/test_comment.py
from gemini_service import CuratorAIService
from dotenv import load_dotenv

load_dotenv()

service = CuratorAIService()

# 테스트 책
test_books = [
    {
        "id": 1,
        "title": "브랜드의 시작",
        "author": "Josh",
        "theme": "work",
        "description": "브랜드 전략"
    },
    {
        "id": 2,
        "title": "중고생이 꼭 읽어야 할 한국단편소설 50",
        "author": "김동인",
        "theme": "healing",
        "description": "한국 단편소설 모음"
    },
    {
        "id": 3,
        "title": "에도의 심리학",
        "author": "양준석",
        "theme": "growth",
        "description": "인문학적 통찰"
    }
]

print("🧪 AI 멘트 생성 테스트\n")

results = service.generate_comments_for_books(test_books)

for result in results:
    print(f"\n📚 책: {result['book_id']}")
    print(f"👤 큐레이터: {result['curator_name']} ({result['curator_specialty']})")
    print(f"💬 멘트: {result['comment']}")
    print("-" * 80)
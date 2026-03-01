from unified import (
    BookCandidate,
    CompareRequest,
    CuratorCommentRequest,
    DiscussRequest,
    RecommendRequest,
    UnifiedAIService,
)


def run_smoke_test() -> None:
    service = UnifiedAIService()

    books = [
        BookCandidate(id=1, title="딥 워크", author="칼 뉴포트", theme="work", category="자기계발"),
        BookCandidate(id=2, title="불안", author="알랭 드 보통", theme="healing", category="인문"),
        BookCandidate(id=3, title="아토믹 해빗", author="제임스 클리어", theme="goals", category="자기계발"),
    ]

    recommend_result = service.recommend(
        RecommendRequest(
            user_message="업무 집중력을 높일 수 있는 실용서를 추천해줘",
            profile_summary="업무/성장 테마 선호",
            candidates=books,
            top_k=2,
        )
    )
    assert len(recommend_result.recommended_ids) == 2

    compare_result = service.compare(
        CompareRequest(
            profile_summary="짧고 실전적인 책 선호",
            books=books[:2],
        )
    )
    assert compare_result.winner_book_id in [1, 2]

    discuss_result = service.discuss(
        DiscussRequest(
            topic="자기계발서는 정말 실천에 도움이 되는가",
            user_message="너 생각은 어때?",
            context_chunks=["행동 변화는 습관의 반복으로 강화된다."],
        )
    )
    assert discuss_result.answer

    curator_result = service.curator_comment(
        CuratorCommentRequest(
            book=books[0],
            curator_name="이준호",
            curator_specialty="자기계발 전문",
        )
    )
    assert curator_result.comment

    print("unified service smoke test passed")


if __name__ == "__main__":
    run_smoke_test()

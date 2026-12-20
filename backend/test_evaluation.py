
from app.services.rag_service import generate_rag_response


TEST_CASES = [
    {
        "question": "How much time should I spend learning every weekday?",
        "expected_keywords": ["1.5", "2"],
        "expected_page": 1
    },
    {
        "question": "How much time is allocated for AI/ML learning?",
        "expected_keywords": ["1 hour"],
        "expected_page": 1
    },
    {
        "question": "How much time is allocated for weekday DSA?",
        "expected_keywords": ["25 minutes"],
        "expected_page": 1
    },
    {
        "question": "How much time is allocated for daily recap?",
        "expected_keywords": ["20 minutes"],
        "expected_page": 1
    },
    {
        "question": "How much time should I spend on Saturday project work?",
        "expected_keywords": ["3", "4"],
        "expected_page": 1
    },
    {
        "question": "How much time is allocated for Saturday system design?",
        "expected_keywords": ["1 hour"],
        "expected_page": 1
    },
    {
        "question": "What is the total weekly learning time?",
        "expected_keywords": ["10", "12"],
        "expected_page": 1
    },
    {
        "question": "What should I learn in Month 1?",
        "expected_keywords": ["foundations", "math"],
        "expected_page": 2
    },
    {
        "question": "What is the focus of Months 3–4?",
        "expected_keywords": ["deep learning"],
        "expected_page": 2
    },
    {
        "question": "What is the focus of Month 7?",
        "expected_keywords": ["mlops", "deployment"],
        "expected_page": 2
    }
]


def evaluate_answer(answer: str, expected_keywords: list[str]) -> bool:
    answer = answer.lower()

    return all(
        keyword.lower() in answer
        for keyword in expected_keywords
    )


def evaluate_source(sources: list[dict], expected_page: int) -> bool:
    return any(
        source["page_number"] == expected_page
        for source in sources
    )


def run_evaluation():

    total = len(TEST_CASES)
    answer_passed = 0
    source_passed = 0
    fully_passed = 0

    print("\n========== RAG EVALUATION ==========\n")

    for index, test in enumerate(TEST_CASES, start=1):

        result = generate_rag_response(test["question"])

        answer_ok = evaluate_answer(
            result["answer"],
            test["expected_keywords"]
        )

        source_ok = evaluate_source(
            result["sources"],
            test["expected_page"]
        )

        if answer_ok:
            answer_passed += 1

        if source_ok:
            source_passed += 1

        if answer_ok and source_ok:
            fully_passed += 1

        print(f"\nTest {index}: {test['question']}")
        print("Answer:", result["answer"])
        print("Expected keywords:", test["expected_keywords"])
        print("Answer evaluation:", "PASS" if answer_ok else "FAIL")
        print("Source evaluation:", "PASS" if source_ok else "FAIL")

    print("\n========== FINAL RESULTS ==========")

    print(f"Total tests: {total}")
    print(f"Answer accuracy checks: {answer_passed}/{total}")
    print(f"Source retrieval checks: {source_passed}/{total}")
    print(f"Complete passes: {fully_passed}/{total}")

    print(
        f"Overall pass rate: {(fully_passed / total) * 100:.2f}%"
    )


if __name__ == "__main__":
    run_evaluation()


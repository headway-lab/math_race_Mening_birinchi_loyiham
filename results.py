def calculate_bonus(avg_time: float) -> int:
    """O'rtacha vaqtga qarab bonus ball qaytaradi"""

    if avg_time < 3:
        return 20
    elif avg_time < 5:
        return 10
    else:
        return 0


def calculate_results(correct_count: int, total_time: float, questions: int) -> dict:
    """O'yinning umumiy natijalarini hisoblaydi"""

    if questions <= 0:
        raise ValueError("Savollar soni 0 dan katta bo'lishi kerak!")

    avg_time = total_time / questions
    base_score = correct_count * 10
    bonus = calculate_bonus(avg_time)
    umumiy_ball = base_score + bonus

    return {
        "questions": questions,
        "correct_count": correct_count,
        "total_time": total_time,
        "avg_time": avg_time,
        "base_score": base_score,
        "bonus": bonus,
        "final_score": umumiy_ball,
    }


def get_motivation(score: int) -> str:
    """Yakuniy ballga qarab Mativatsion gap yozadi"""

    if score >= 90:
        return "Ajoyib siz matematiksiz"
    elif score >= 60 and score < 90:
        return "Yaxshi natija! Shunday davom eting"
    else:
        return "Ko'proq mashq qiling"


def show_results(results: dict) -> None:
    """O'yin natijalarini Terminalga chiqaradi"""

    motivation = get_motivation(results["final_score"])

    print("=" * 50)
    print("-" * 10, "🏁 O'YIN NATIJALARI", "-" * 10)
    print("=" * 50)

    print(f"Jami savollar: {results['questions']}" )
    print(f"To'g'ri javoblar: {results['correct_count']}")
    print(f"Noto'g'ri javoblar: ", results["questions"] - results['correct_count'])
    print(f"Umumiy vaqt: {results['total_time']:.2f}")
    print(f"O'rtacha vaqt: {results['avg_time']:.2f}")
    print(f"Asosiy ball: {results['base_score']}")
    print(f"Bonus ball: {results['bonus']}")
    print(f"Yakuniy Ball:       {results['final_score']}")
    print(motivation)

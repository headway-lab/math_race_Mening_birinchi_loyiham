from problems import generate_problem
from timer import start_timer, end_timer
from results import calculate_results, show_results

def show_welcome() -> None:
    """O'yinga xush kelibsiz oynasini chiqaradi"""

    print("-" * 50 + "\n")
    print("🏁 MATH RACE".center(50))
    print(" " * 5, "Matematik tezligingizni sinab ko'ring!", " " * 5)
    print("-" * 50)
    print("📋 O'yin qoidalari:")
    print("• Jami 10 ta matematik savol.")
    print("• Har bir to'g'ri javob — 10 ball.")
    print("• Tezkor javoblar uchun bonus ball.")
    print("• Maksimal natija — 120 ball.")
    print("-" * 50 + "\n")
    print("🎮 Qiyinlik darajalari:")
    print("1. Oddiy — qo'shish, ayirish, ko'paytirish, bo'lish.")
    print("2. Murakkab — arifmetik amallar, ildiz va daraja.")
    print("-" * 50 + "\n")


def select_level() -> int:
    """Foydalanuvchidan qiyinlik darajasini tanlashni so'raydi"""

    while True:
        try:
            n = int(input("1 yoki 2 sonini kiriting:"))

            if n == 1 or n == 2:
                return n
            else:
                print("Faqat 1 yoki 2 sonini kiritng! ")

        except ValueError:
            print("Iltimos butun son kiriting!")


def check_answer(user_answer: str, correct_answer: int | float) -> bool:
    """Foydalanuvchining javobini tekshiradi"""

    try:
        float_son = float(user_answer.replace(",", "."))
        farq = abs(float_son - correct_answer)
        return farq < 0.0001
    except ValueError:
        return False


def play_game(level: int) -> None:
    """Matematik o'yinni Asosiy jarayonini boshqaradi"""

    questions = 10
    correct_count = 0
    total_time = 0.0

    for i in range(1, questions + 1):
        savol, javob = generate_problem(level)
        start = start_timer()
        user_answer = input(f"[{i}/{questions}] {savol}")
        elapsed = end_timer(start)
        total_time += elapsed

        if check_answer(user_answer, javob):
            correct_count += 1
            print("✅ To'g'ri!")
        else:
            print(f"❌ Noto'g'ri! To'g'ri javob: {javob}")

        print(f"Sarflangan vaqt {elapsed:.2f} sekund")

    natija = calculate_results(correct_count, total_time, questions)
    show_results(natija)


def main() -> None:
    """Dasturning asosiy boshqaruv funksiyasi"""

    show_welcome()
    level = select_level()
    play_game(level)

if __name__ == "__main__":
    main()

from main import check_answer
from results import calculate_bonus

assert check_answer("25", 25) == True
assert check_answer("30", 25) == False
assert check_answer("salom", 22) == False
assert check_answer("2,5", 2.5) == True

assert calculate_bonus(2.6) == 20

print("Barcha testlar muvaffaqiyatli o'tdi!")

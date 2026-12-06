import random
import math

def random_sonlar():
    a = random.randint(1,20)
    b = random.randint(1,20)
    return a, b

def generate_basic() -> tuple [str, int]:
    """Randomli son yaratadi"""

    a = random.randint(1, 20)
    b = random.randint(1, 20)

    matematik_amallar = random.choice(["+", "-", "*", "/"])

    if matematik_amallar == "+":
        javob = a + b

    elif matematik_amallar == "-":
        if a < b:
            a, b = b, a
        javob = a - b

    elif matematik_amallar == "*":
        javob = a * b

    elif matematik_amallar == "/":
        a = a * b
        javob = a // b

    savol = f"{a} {matematik_amallar} {b} = "

    return savol, javob


def generate_advanced() -> tuple[str, float]:
    """Murakkab matematik misol va javob yaratadi"""

    amal = random.choice(["sqrt", "pow" ])

    if amal == "sqrt":
        rand = random.randint(2, 20)
        kvadrat = rand * rand
        savol = f"sqrt({kvadrat}) = "
        javob = math.sqrt(kvadrat)
    else:
        a = random.randint(2,10)
        b = random.randint(2, 4)
        savol = f"{a} ** {b} = "
        javob = math.pow(a, b)

    return savol, javob

def generate_problem(level: int) -> tuple[str, int | float]:
    """Tanlangan darajaga mos matematik masala yaratadi"""

    if level == 1:
        return generate_basic()
    elif level == 2:
        b = random.randint(1, 100)
        if b <= 70:
            return generate_basic()
        else:
            return generate_advanced()
    else:
        raise ValueError("Faqat 1 yoki 2 darajani tanlang!")

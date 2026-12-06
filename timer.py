from datetime import datetime

def start_timer() -> datetime:
    """Boshlanish vaqtini qaytaradi"""

    vaqt = datetime.now()

    return vaqt

def end_timer(start: datetime) -> float:
    """Sarflangan vaqtni sekundlarda qaytaradi"""

    end = datetime.now()
    farq  = end - start
    sekund = farq.total_seconds()

    return sekund

# start = start_timer()

# input("8 * 7 = ")

# sekund = end_timer(start)

# print(f"Sarflangan vaqt: {sekund:.2f} sekund")

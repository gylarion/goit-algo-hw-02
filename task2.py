from collections import deque


def is_palindrome(text: str) -> bool:
    """Перевіряє, чи є рядок паліндромом, використовуючи deque."""

    clean_text = "".join(char.lower() for char in text if char.isalnum())

    dq = deque(clean_text)

    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False

    return True


if __name__ == "__main__":
    samples = [
        "Hello world",
        "Hello",
        "Qarbabraq",
        "Step on no pets",
        "12321",
        "Python"
    ]

    for s in samples:
        result = is_palindrome(s)
        print(f"{s!r} -> {result}")

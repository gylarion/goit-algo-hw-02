from queue import Queue
import time
import random


request_queue = Queue()
request_id = 0


def generate_request():
    """Генерує нову заявку та додає її в чергу."""
    global request_id
    request_id += 1
    request = f"Заявка №{request_id}"
    request_queue.put(request)
    print(f"[+] Створено: {request}")


def process_request():
    """Обробляє заявку, якщо черга не порожня."""
    if not request_queue.empty():
        request = request_queue.get()
        print(f"[*] Обробляється: {request}")
        time.sleep(0.5)
        print(f"[✓] Завершено: {request}")
    else:
        print("[!] Черга порожня, немає заявок для обробки.")


def main():
    print("Система обробки заявок запущена. Натисніть Ctrl+C для завершення, якщо програма була запущена через консоль.")
    try:
        while True:
            generate_request()

            process_request()

            time.sleep(random.uniform(0.5, 1.5))
    except KeyboardInterrupt:
        print("\nПрограма завершена користувачем.")


if __name__ == "__main__":
    main()

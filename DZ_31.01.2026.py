import asyncio


async def send_email(recipient: str, delay: int):
    """
    Асинхронная функция для отправки письма получателю с указанной задержкой
    """
    print(f"Начинаю отправку письма для {recipient}... (задержка: {delay} сек)")

    # Имитация времени отправки письма
    await asyncio.sleep(delay)

    print(f"Письмо для {recipient} успешно отправлено! (задержка составила {delay} сек)")
    return f"Письмо для {recipient} доставлено"


async def main():
    """
    Основная асинхронная функция программы
    """
    # Список пользователей и задержек отправки(для проверки работы без пользователей уберите пользователей)
    users = [("Alice", 2), ("Bob", 3), ("Charlie", 1), ("Diana", 4)]

    print("=" * 60)
    print("ПОЧТОВЫЙ СЕРВИС - КОНКУРЕНТНАЯ ОТПРАВКА ПИСЕМ")
    print("=" * 60)

    # Проверка на пустой список
    if not users:
        print("Нет писем для отправки. Список получателей пуст.")
        print("-" * 60)
        print("Работа программы завершена.")
        return

    print(f"Всего писем для отправки: {len(users)}")
    print(f"Получатели: {', '.join([user[0] for user in users])}")
    print("-" * 60)

    # Создаем список задач для конкурентной отправки
    tasks = []
    for recipient, delay in users:
        # Создаем асинхронную задачу для каждого получателя
        task = asyncio.create_task(send_email(recipient, delay))
        tasks.append(task)

    # Ожидаем выполнения всех задач и собираем результаты
    results = await asyncio.gather(*tasks)

    print("-" * 60)
    print("РЕЗУЛЬТАТЫ ОТПРАВКИ:")
    for result in results:
        print(f" {result}")
    print("-" * 60)
    print("Работа программы завершена.")

# Запуск программы
if __name__ == "__main__":
    asyncio.run(main())
from db import get_connection

def show_phonebook():
    # Используем context manager для автоматического закрытия connection и cursor
    with get_connection() as conn:
        with conn.cursor() as cur:
            # Выполняем запрос на выборку всех данных
            cur.execute("SELECT * FROM phonebook;")
            
            # Получаем все строки
            rows = cur.fetchall()
            
            # Проверяем, есть ли данные
            if not rows:
                print("Таблица phonebook пуста.")
                return

            # Печатаем заголовок (опционально, для красоты)
            print(f"{'ID':<4} | {'Имя':<15} | {'Фамилия':<15} | {'Телефон':<15}")
            print("-" * 55)

            # Выводим каждую строку
            for row in rows:
                id, name, surname, phone = row
                print(f"{id:<4} | {name:<15} | {surname:<15} | {phone:<15}")

if __name__ == "__main__":
    show_phonebook()
import json
import re

# 1. Шаблон регулярного выражения для поиска email.
# "Найди текст, где есть буквы/цифры, потом знак @, потом опять буквы, точка и буквы".
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

# Список, куда мы будем складывать найденные имейлы
found_emails = []

# 2. Открываем наш файл лога
with open('email.json', 'r', encoding='utf-8') as log_file:
    # Читаем файл построчно
    for line in log_file:
        line = line.strip()  # Убираем лишние пробелы и символ переноса \n
        if not line:
            continue  # Пропускаем пустые строки, если они есть

        # 3. Парсим строку как JSON (превращаем её в словарь Python)
        log_data = json.loads(line)
        log_message = log_data['msg']  # Забираем текст сообщения
        log_status = log_data['status']  # Забираем статус (success или error)

        # 4. Используем regex, чтобы найти email внутри текста сообщения msg
        # re.search ищет совпадение по нашему шаблону внутри строки
        match = re.search(email_pattern, log_message)

        if match:
            email = match.group()  # Вытаскиваем найденный текст email
            print(f"[{log_status.upper()}] Нашли пользователя: {email}")
            found_emails.append(email)

# Выводим итог
print("\nВсе найденные email-адреса из логов:")
print(found_emails)
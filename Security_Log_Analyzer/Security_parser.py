import json
import re

# 1. Регулярное выражение для поиска IP-адреса (IPv4)
ip_pattern = r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}'

# 2. Множество (set) для хранения уникальных IP-адресов хакеров.
suspicious_ips = set()

# 3. Открываем файл
with open('Security_log.json', 'r', encoding='utf-8') as log_file:
    for line in log_file:
        line = line.strip()
        if not line:
            continue

        # 4. Превращаем JSON строку в словарь
        log_data = json.loads(line)
        status = log_data['status']
        message = log_data['message']

        # 5. Фильтруем события: ищем только ошибки (ERROR)
        # И только те, где пытались взломать админку ("admin" в сообщении)
        if status == "ERROR" and "admin" in message:

            # 6. Ищем IP-адрес в тексте сообщения с помощью регулярки
            match = re.search(ip_pattern, message)

            if match:
                ip_address = match.group()  # Вытаскиваем сам IP
                print(f"Обнаружена попытка взлома! IP: {ip_address}")

                # Добавляем IP в наше множество
                suspicious_ips.add(ip_address)

# 7. Выводим результат
if suspicious_ips:
    print("\nОбнаружены подозрительные IP-адреса хакеров:")
    for ip in suspicious_ips:
        print(f" - {ip}")
else:
    print("Подозрительных активностей не обнаружено.")


import csv
import re

# читаем адресную книгу
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

# Пункт 1: Нормализация ФИО
for contact in contacts_list[1:]:
    full_name = ' '.join(contact[:3]).split()

    contact[0] = full_name[0] if len(full_name) > 0 else ''
    contact[1] = full_name[1] if len(full_name) > 1 else ''
    contact[2] = full_name[2] if len(full_name) > 2 else ''

# Пункт 2: Форматирование телефонов
def format_phone(phone):
    if not phone:
        return ''

    phone = phone.strip()
    # Основной номер
    phone_pattern = r'(\+7|8)?\s*\(?(\d{3})\)?\s*[\s-]?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})'
    match = re.search(phone_pattern, phone)

    if match:
        code = match.group(2)
        part1 = match.group(3)
        part2 = match.group(4)
        part3 = match.group(5)
        formatted = f"+7({code}){part1}-{part2}-{part3}"

        # Добавочный номер (без пробела после точки)
        ext_pattern = r'(доб\.?|д\.|доб)\s*\.?\s*(\d+)'
        ext_match = re.search(ext_pattern, phone, re.IGNORECASE)
        if ext_match:
            formatted += f" доб.{ext_match.group(2)}"  # без пробела после точки

        return formatted
    return phone

for contact in contacts_list[1:]:
    contact[5] = format_phone(contact[5])

# Пункт 3: Объединение дубликатов по ФАМИЛИИ, ИМЕНИ и ОТЧЕСТВУ
unique_contacts = {}
for contact in contacts_list[1:]:
    # Ключ по трем полям: фамилия, имя, отчество
    key = (contact[0].lower(), contact[1].lower(), contact[2].lower())

    if key not in unique_contacts:
        unique_contacts[key] = contact.copy()
    else:
        existing = unique_contacts[key]
        for i in range(len(contact)):
            if contact[i] and not existing[i]:
                existing[i] = contact[i]

# Собираем итоговый список с заголовком
result_list = [contacts_list[0]] + list(unique_contacts.values())

# Сохраняем результат (newline='' убирает лишние пустые строки)
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(result_list)

# Проверка результата
print(f"Было записей: {len(contacts_list)-1}")
print(f"Стало записей: {len(result_list)-1}")

# Проверка на пустую строку в конце файла
with open("phonebook.csv", "r", encoding="utf-8") as f:
    lines = f.readlines()
    print(f"Строк в файле: {len(lines)}")
    if lines and lines[-1].strip() == '':
        print("Есть пустая строка в конце")
    else:
        print("Нет пустой строки в конце")
from pprint import pprint
import csv
import re

# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ

# Пункт 1: Нормализация ФИО (без регулярных выражений)
for contact in contacts_list[1:]:  # пропускаем заголовок
    # Объединяем первые три поля и разбиваем по пробелам
    full_name = ' '.join(contact[:3]).split()

    # Распределяем по полям lastname, firstname, surname
    contact[0] = full_name[0] if len(full_name) > 0 else ''
    contact[1] = full_name[1] if len(full_name) > 1 else ''
    contact[2] = full_name[2] if len(full_name) > 2 else ''

# Пункт 2: Форматирование телефонов (с использованием регулярных выражений)
def format_phone(phone):
    if not phone:
        return ''

    # Регулярное выражение для поиска номера
    phone_pattern = r'(\+7|8)?\s*\(?(\d{3})\)?\s*[\s-]?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})'
    match = re.search(phone_pattern, phone)

    if match:
        code = match.group(2)
        part1 = match.group(3)
        part2 = match.group(4)
        part3 = match.group(5)
        formatted = f"+7({code}){part1}-{part2}-{part3}"

        # Поиск добавочного номера
        ext_pattern = r'доб\.?\s*(\d+)'
        ext_match = re.search(ext_pattern, phone, re.IGNORECASE)
        if ext_match:
            formatted += f" доб.{ext_match.group(1)}"

        return formatted
    return phone

for contact in contacts_list[1:]:
    contact[5] = format_phone(contact[5])

# Пункт 3: Объединение дубликатов (группировка по Фамилии и Имени)
unique_contacts = {}
for contact in contacts_list[1:]:
    key = (contact[0].lower(), contact[1].lower())  # группируем по ФИ

    if key not in unique_contacts:
        unique_contacts[key] = contact
    else:
        # Объединяем поля с существующей записью
        existing = unique_contacts[key]
        for i in range(len(contact)):
            if contact[i] and not existing[i]:
                existing[i] = contact[i]

# Собираем итоговый список с заголовком
result_list = [contacts_list[0]] + list(unique_contacts.values())

# TODO 2: сохраните получившиеся данные в другой файл
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(result_list)

print("\nОбработка завершена. Результат сохранен в phonebook.csv")
pprint(result_list)
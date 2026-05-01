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
    phone_pattern = r'(\+7|8)?\s*\(?(\d{3})\)?\s*[\s-]?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})'
    match = re.search(phone_pattern, phone)

    if match:
        code = match.group(2)
        part1 = match.group(3)
        part2 = match.group(4)
        part3 = match.group(5)
        formatted = f"+7({code}){part1}-{part2}-{part3}"

        ext_pattern = r'(доб\.?|д\.|доб)\s*\.?\s*(\d+)'
        ext_match = re.search(ext_pattern, phone, re.IGNORECASE)
        if ext_match:
            formatted += f" доб.{ext_match.group(2)}"

        return formatted
    return phone

for contact in contacts_list[1:]:
    contact[5] = format_phone(contact[5])

# Пункт 3: Объединение дубликатов (только по ФАМИЛИИ и ИМЕНИ, как в задании)
unique_contacts = {}
for contact in contacts_list[1:]:
    # Ключ только по фамилии и имени (отчество не учитываем)
    key = (contact[0].lower(), contact[1].lower())

    if key not in unique_contacts:
        unique_contacts[key] = contact.copy()  # важно: создаем копию
    else:
        existing = unique_contacts[key]
        for i in range(len(contact)):
            # Если в новой записи есть данные, а в старой нет - добавляем
            if contact[i] and not existing[i]:
                existing[i] = contact[i]
            # Если в обеих есть, берем ту, где больше символов (более полная)
            elif contact[i] and existing[i] and len(contact[i]) > len(existing[i]):
                existing[i] = contact[i]

# Собираем итоговый список с заголовком
result_list = [contacts_list[0]] + list(unique_contacts.values())

# Проверяем результат
print("\n=== Результат объединения ===")
for contact in result_list[1:]:
    print(f"{contact[0]} {contact[1]} {contact[2]} | Тел: {contact[5] or 'нет'} | Email: {contact[6] or 'нет'} | Должность: {contact[4] or 'нет'}")

# Сохраняем результат
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(result_list)

print(f"\nБыло записей: {len(contacts_list)-1}")
print(f"Стало записей: {len(result_list)-1}")
print(f"Объединено дублей: {len(contacts_list) - len(result_list)}")
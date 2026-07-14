# Список файлов, которые надо объединить
file_names = ['1.txt', '2.txt', '3.txt']

# Словарь: для каждого файла сохраним его строки
files_data = []

# Читаем каждый файл
for name in file_names:
    with open(name, 'r', encoding='utf-8') as f:
        lines = f.readlines()          # читаем все строки в список
        files_data.append((name, lines))  # запоминаем имя и строки

# Сортируем по количеству строк (по длине списка lines)
files_data.sort(key=lambda x: len(x[1]))

# Теперь создаём итоговый файл
with open('result.txt', 'w', encoding='utf-8') as out:
    for name, lines in files_data:
        out.write(name + '\n')          # пишем имя файла
        out.write(str(len(lines)) + '\n')  # пишем количество строк
        out.writelines(lines)           # пишем сами строки

print("Готово! Смотрите result.txt")
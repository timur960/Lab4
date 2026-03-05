import json
import os
from translator_package import gtrans_module, gtrans3_module, deep_module

# Читання конфігу
with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

text_file = config["text_file"]
target_lang = config["target_lang"]
output = config["output"]
max_chars = config.get("max_chars", float('inf'))
max_words = config.get("max_words", float('inf'))
max_sentences = config.get("max_sentences", float('inf'))
module_name = config["module"]

# Вибір модуля
if module_name == "gtrans_module":
    module = gtrans_module
elif module_name == "gtrans3_module":
    module = gtrans3_module
elif module_name == "deep_module":
    module = deep_module
else:
    print("Помилка: невідомий модуль")
    exit()

# Перевірка файлу
if not os.path.exists(text_file):
    print(f"Помилка: файл {text_file} не знайдено")
    exit()

# Інформація про файл
file_size = os.path.getsize(text_file)
with open(text_file, "r", encoding="utf-8") as f:
    full_text = f.read()

total_chars = len(full_text)
total_words = len(full_text.split())
total_sentences = full_text.count('.') + full_text.count('!') + full_text.count('?')

print(f"Файл: {text_file}")
print(f"Розмір файлу: {file_size} байт")
print(f"Кількість символів: {total_chars}")
print(f"Кількість слів: {total_words}")
print(f"Кількість речень: {total_sentences}")

# Визначення мови
detected = module.LangDetect(full_text[:100], "lang")
print(f"Мова тексту: {detected}\n")

# Читання з обмеженнями
text_to_translate = ""
char_count = 0
word_count = 0
sentence_count = 0

sentences = full_text.replace('!', '.').replace('?', '.').split('.')

for sentence in sentences:
    sentence = sentence.strip()
    if not sentence:
        continue
    
    new_chars = len(sentence) + 1
    new_words = len(sentence.split())
    
    if (char_count + new_chars > max_chars or 
        word_count + new_words > max_words or 
        sentence_count >= max_sentences):
        break
    
    text_to_translate += sentence + ". "
    char_count += new_chars
    word_count += new_words
    sentence_count += 1

print(f"Зчитано: {char_count} символів, {word_count} слів, {sentence_count} речень\n")

# Переклад
translated = module.TransLate(text_to_translate.strip(), "auto", target_lang)

# Вивід
if output == "screen":
    print(f"Мова перекладу: {target_lang}")
    print(f"Використаний модуль: {module_name}")
    print(f"\nПерекладений текст:\n{translated}")
elif output == "file":
    lang_code = module.CodeLang(target_lang)
    output_file = text_file.replace(".txt", f"_{lang_code}.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(translated)
    print("Ok")
else:
    print("Помилка: невідомий тип виводу")
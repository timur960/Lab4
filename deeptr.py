from translator_package import NAME, AUTHOR
from translator_package import deep_module

print("="*40)
print(f"Демонстрація пакету (deep_translator): {NAME}")
print(f"Розробник: {AUTHOR}")
print("="*40)

print("\n1. Тестування функції TransLate:")
print(f"Переклад 'Hello world' (en -> uk): {deep_module.TransLate('Hello world', 'en', 'uk')}")

print("\n2. Тестування функції LangDetect:")
print(f"Визначення мови 'Bonjour': {deep_module.LangDetect('Bonjour', 'all')}")

print("\n3. Тестування функції CodeLang:")
print(f"Код для 'french': {deep_module.CodeLang('french')}")
print(f"Назва для 'de': {deep_module.CodeLang('de')}")

print("\n4. Тестування функції LanguageList:")
print("(Список мов підтримуваних deep_translator)")

print("Результат роботи функції: ", deep_module.LanguageList("file", "Робота працює"))
print("Перевірте створений файл languages.txt")
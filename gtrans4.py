from translator_package import NAME, AUTHOR
from translator_package import gtrans_module

print("="*40)
print(f"Демонстрація пакету: {NAME}")
print(f"Розробник: {AUTHOR}")
print("="*40)

print("\n1. Тестування функції TransLate:")
print(f"Переклад 'Добрий день' (uk -> en): {gtrans_module.TransLate('Добрий день', 'uk', 'en')}")

print("\n2. Тестування функції LangDetect:")
print(f"Визначення мови слова 'Bonjour': {gtrans_module.LangDetect('Bonjour', 'all')}")
print(f"Тільки код мови: {gtrans_module.LangDetect('Bonjour', 'lang')}")

print("\n3. Тестування функції CodeLang:")
print(f"Код для 'ukrainian': {gtrans_module.CodeLang('ukrainian')}")
print(f"Назва для 'fr': {gtrans_module.CodeLang('fr')}")

print("\n4. Тестування функції LanguageList (вивід на екран):")
gtrans_module.LanguageList("screen", "Добрий день")
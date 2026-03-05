from translator_package import NAME, AUTHOR
from translator_package import gtrans3_module

print("="*40)
print(f"Демонстрація пакету (mod2 - googletrans 3.1.0a0): {NAME}")
print(f"Розробник: {AUTHOR}")
print("="*40)

print("\n1. Тестування функції TransLate:")
print(f"Переклад 'Привіт, світе' (uk -> de): {gtrans3_module.TransLate('Привіт, світе', 'uk', 'de')}")

print("\n2. Тестування функції LangDetect:")
print(f"Визначення мови слова 'Guten Tag': {gtrans3_module.LangDetect('Guten Tag', 'all')}")

print("\n3. Тестування функції CodeLang:")
print(f"Код для 'german': {gtrans3_module.CodeLang('german')}")
print(f"Назва для 'es': {gtrans3_module.CodeLang('es')}")

print("\n4. Тестування функції LanguageList:")
gtrans3_module.LanguageList("screen")
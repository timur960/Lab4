import sys
from googletrans import Translator, LANGUAGES

# Перевірка версії Python
if sys.version_info >= (3, 13):
    print("УВАГА: googletrans 3.1.0a0 не підтримує Python 3.13+")
    print("Рекомендується Python 3.12 або нижче")

translator = Translator()

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if scr.lower() == 'auto':
            result = translator.translate(text, dest=dest.lower())
        else:
            result = translator.translate(text, src=scr.lower(), dest=dest.lower())
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        detected = translator.detect(text)
        
        if set == "lang":
            return detected.lang
        elif set == "confidence":
            return str(detected.confidence)
        else:
            return f"{detected.lang}, {detected.confidence}"
    except Exception as e:
        return f"Помилка: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Помилка: мову не знайдено"

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        if text:
            output = f"{'N':<5}{'Language':<20}{'ISO-639 code':<15}{'Text'}\n"
            output += "-" * 70 + "\n"
            for i, (code, name) in enumerate(LANGUAGES.items(), 1):
                translated = translator.translate(text, dest=code)
                output += f"{i:<5}{name.capitalize():<20}{code:<15}{translated.text}\n"
        else:
            output = f"{'N':<5}{'Language':<20}{'ISO-639 code'}\n"
            output += "-" * 50 + "\n"
            for i, (code, name) in enumerate(LANGUAGES.items(), 1):
                output += f"{i:<5}{name.capitalize():<20}{code}\n"
        
        if out == "file":
            with open("languages.txt", "w", encoding="utf-8") as f:
                f.write(output)
            return "Ok"
        else:
            print(output)
            return "Ok"
    except Exception as e:
        return f"Помилка: {e}"
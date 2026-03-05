from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

# Словник мов (скорочений, deep-translator підтримує менше мов)
LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if scr.lower() == 'auto':
            scr = detect(text)
        
        translator = GoogleTranslator(source=scr.lower(), target=dest.lower())
        result = translator.translate(text)
        return result
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        detected = detect_langs(text)[0]
        lang = detected.lang
        confidence = detected.prob
        
        if set == "lang":
            return lang
        elif set == "confidence":
            return str(confidence)
        else:
            return f"{lang}, {confidence}"
    except Exception as e:
        return f"Помилка: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    
    # Перевіряємо чи це код
    if lang in LANGUAGES.values():
        for name, code in LANGUAGES.items():
            if code == lang:
                return name.capitalize()
    
    # Перевіряємо чи це назва
    if lang in LANGUAGES:
        return LANGUAGES[lang]
    
    return "Помилка: мову не знайдено"

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        if text:
            output = f"{'N':<5}{'Language':<20}{'ISO-639 code':<15}{'Text'}\n"
            output += "-" * 70 + "\n"
            for i, (name, code) in enumerate(LANGUAGES.items(), 1):
                try:
                    translator = GoogleTranslator(source='auto', target=code)
                    translated = translator.translate(text)
                    output += f"{i:<5}{name.capitalize():<20}{code:<15}{translated}\n"
                except:
                    output += f"{i:<5}{name.capitalize():<20}{code:<15}[помилка]\n"
        else:
            output = f"{'N':<5}{'Language':<20}{'ISO-639 code'}\n"
            output += "-" * 50 + "\n"
            for i, (name, code) in enumerate(LANGUAGES.items(), 1):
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
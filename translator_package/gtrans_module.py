from googletrans import Translator, LANGUAGES

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        import asyncio
        
        async def translate():
            translator = Translator()
            if scr.lower() == 'auto':
                result = await translator.translate(text, dest=dest.lower())
            else:
                result = await translator.translate(text, src=scr.lower(), dest=dest.lower())
            return result.text
        
        return asyncio.run(translate())
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        import asyncio
        
        async def detect():
            translator = Translator()
            return await translator.detect(text)
        
        detected = asyncio.run(detect())
        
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
        import asyncio
        
        async def get_translations():
            translator = Translator()
            results = []
            
            for code, name in LANGUAGES.items():
                if text:
                    translated = await translator.translate(text, dest=code)
                    results.append((name, code, translated.text))
                else:
                    results.append((name, code, ""))
            return results
        
        translations = asyncio.run(get_translations())
        
        # Форматування таблиці
        if text:
            output = f"{'N':<5}{'Language':<20}{'ISO-639 code':<15}{'Text'}\n"
            output += "-" * 70 + "\n"
            for i, (name, code, trans) in enumerate(translations, 1):
                output += f"{i:<5}{name.capitalize():<20}{code:<15}{trans}\n"
        else:
            output = f"{'N':<5}{'Language':<20}{'ISO-639 code'}\n"
            output += "-" * 50 + "\n"
            for i, (name, code, _) in enumerate(translations, 1):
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
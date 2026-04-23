from deep_translator import GoogleTranslator

print("🌍 Language Translator Tool")
print("Type 'exit' to quit\n")

while True:
    text = input("Enter text: ")

    if text.lower() == "exit":
        print("Goodbye 👋")
        break

    target_lang = input("Enter target language (te, hi, fr, es): ")

    try:
        translated = GoogleTranslator(source='auto', target=target_lang).translate(text)
        print("✅ Translated:", translated)
        print("-" * 40)

    except Exception as e:
        print("❌ Error:", e)
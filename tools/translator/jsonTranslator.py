from deep_translator import GoogleTranslator
import re, json, sys

def translate_and_print(input_file, output_file, iL, oL):
    format_specifier_pattern = re.compile(r'%(\d+\$)?[\d\.]*[a-zA-Z]')
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        length = len(data)

    translator = GoogleTranslator(source=iL, target=oL) # replace target with language symbol
    translated_data = {}
    print(f"{'ORIGINAL (EN)':<50} | {'TRANSLATION':<50}")
    print("-" * 105)
    myVal = 0

    for key, value in data.items():
        original_text = value.get("text", "")
        myVal += 1
        if format_specifier_pattern.search(original_text):
            new_key = key
            translated_data[new_key] = {"text": original_text}
            print(f"{myVal}/{length} - {original_text:<50} | [SKIPPED - MANUAL CHECK REQUIRED]")
        else:
            try:
                translated_text = translator.translate(original_text)
                translated_data[key] = {"text": translated_text}
                print(f"{myVal}/{length} - {original_text:<50} | {translated_text:<50}")
            except Exception as e:
                translated_data[key] = {"text": original_text}
                print(f"{myVal}/{length} - {original_text:<50} | [ERROR: {e}]")

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(translated_data, f, ensure_ascii=False, indent=4)

translate_and_print(str(sys.argv[1]), str(sys.argv[2]), str(sys.argv[3]), str(sys.argv[4])) 
# Recomend using english as base because smaller file-size.

# Command needed: py [scriptName].py [inputFile] [outputFile] [inputLanguageCode] [outputLanguageCode]
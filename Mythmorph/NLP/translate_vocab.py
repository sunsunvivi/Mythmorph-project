import json
from googletrans import Translator
import time

# โหลดคำศัพท์ไทยจากไฟล์
with open("data/vocab_th.json", "r", encoding="utf-8") as f:
    thai_vocab = json.load(f)

translator = Translator()

# ภาษาที่จะให้แปลเป็น
target_langs = {
    "ja": "Japanese"
}

# สร้าง dict เก็บผลลัพธ์
translated_dict = {lang: {} for lang in target_langs.keys()}

for word in thai_vocab:
    for lang in target_langs.keys():
        try:
            translation = translator.translate(word, src="th", dest=lang)
            translated_dict[lang][word] = translation.text
            print(f"แปลคำ '{word}' → [{target_langs[lang]}]: {translation.text}")
            time.sleep(0.5)  # หน่วงเวลาเล็กน้อยเพื่อกันบล็อก
        except Exception as e:
            print(f"Error แปลคำ '{word}' ไป {lang}: {e}")
            translated_dict[lang][word] = ""

# บันทึกผลลัพธ์ลงไฟล์ JSON
for lang, trans in translated_dict.items():
    filename = f"data/vocab_th_to_{lang}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(trans, f, ensure_ascii=False, indent=2)
    print(f"บันทึกคำแปลภาษา {target_langs[lang]} ลง {filename}")

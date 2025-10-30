import os
import json
from pythainlp.tokenize import sent_tokenize, word_tokenize
from pythainlp.tag import pos_tag

# โฟลเดอร์ที่เก็บนิทาน
DATA_DIR = "/Users/nms/Desktop/Mythmorph/data"

thai_vocab = set()

# อ่านนิทานทุกไฟล์
for filename in os.listdir(DATA_DIR):
    if filename.endswith(".txt"):
        with open(os.path.join(DATA_DIR, filename), encoding="utf-8") as f:
            text = f.read()

        # แยกประโยค
        sentences = sent_tokenize(text)

        # แยกคำ + POS Tag
        for sent in sentences:
            words = word_tokenize(sent, engine="newmm")
            tagged = pos_tag(words, corpus="orchid_ud")  # Universal POS Tag
            for word, pos in tagged:
                if pos in ["NOUN", "VERB", "ADJ"]:
                    thai_vocab.add(word)

# แสดงจำนวนคำที่ดึงได้
print(f"พบคำศัพท์ทั้งหมด {len(thai_vocab)} คำ")

# บันทึกเป็น JSON
with open("data/vocab_th.json", "w", encoding="utf-8") as f:
    json.dump(sorted(list(thai_vocab)), f, ensure_ascii=False, indent=2)

print("บันทึกคำศัพท์ลง vocab_th.json แล้ว")
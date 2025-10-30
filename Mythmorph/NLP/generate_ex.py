import json
import random
import os

# โหลดคำศัพท์และคำแปลภาษาอังกฤษ
with open("data/vocab_th_to_en.json", "r", encoding="utf-8") as f:
    vocab_th_en = json.load(f)

# ตัวอย่างรูปแบบโจทย์เติมคำ (Fill-in-the-blank)
def generate_fill_in_blank(vocab_dict, num_questions=10):
    questions = []
    words = list(vocab_dict.keys())
    for _ in range(num_questions):
        word_th = random.choice(words)
        meaning_en = vocab_dict[word_th]
        # สร้างโจทย์เติมคำโดยให้แปลภาษาอังกฤษมา แล้วให้เติมคำไทย
        question = {
            "type": "fill_in_blank",
            "question_text": f"คำแปลภาษาอังกฤษ: '{meaning_en}'",
            "answer": word_th
        }
        questions.append(question)
    return questions

# ตัวอย่างรูปแบบโจทย์จับคู่คำ (Matching)
def generate_matching(vocab_dict, num_pairs=5):
    questions = []
    words = list(vocab_dict.keys())
    selected_words = random.sample(words, min(num_pairs, len(words)))
    # สร้าง list คู่คำ: ไทย - อังกฤษ
    pairs = [{"thai": w, "english": vocab_dict[w]} for w in selected_words]
    # สุ่มคำศัพท์ทั้งสองข้างแยกกัน
    thai_list = [p["thai"] for p in pairs]
    eng_list = [p["english"] for p in pairs]
    random.shuffle(thai_list)
    random.shuffle(eng_list)

    question = {
        "type": "matching",
        "thai_words": thai_list,
        "english_words": eng_list,
        "answer_key": pairs  # คู่ที่ถูกต้อง
    }
    questions.append(question)
    return questions

def main():
    # สร้างแบบฝึกหัดเติมคำ
    fill_in_blank_questions = generate_fill_in_blank(vocab_th_en, num_questions=10)

    # สร้างแบบฝึกหัดจับคู่
    matching_questions = generate_matching(vocab_th_en, num_pairs=5)

    # รวมทุกข้อ
    all_questions = fill_in_blank_questions + matching_questions

    # บันทึกแบบฝึกหัดลงไฟล์ JSON
    os.makedirs("data/exercises", exist_ok=True)
    with open("data/exercises/exercises.json", "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)

    print(f"สร้างแบบฝึกหัดทั้งหมด {len(all_questions)} ข้อ และบันทึกใน data/exercises/exercises.json")

if __name__ == "__main__":
    main()

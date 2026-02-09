import time

def get_typing_data(prompt_text):
    print(f"\nMatnni kiriting: '{prompt_text}'")
    start_time = time.time()
    input_text = input("Yozing va Enter bosing: ")
    end_time = time.time()
    
    # Umumiy vaqtni harflar soniga bo'lib, o'rtacha tezlikni aniqlaymiz
    duration = end_time - start_time
    avg_speed = duration / len(input_text) if len(input_text) > 0 else 0
    return avg_speed, len(input_text)

# 1-urinish
speed1, len1 = get_typing_data("kali_test")

# 2-urinish
speed2, len2 = get_typing_data("kali_test")

# Tahlil
if len1 > 0 and len2 > 0:
    difference = abs(speed1 - speed2)
    print(f"\nFarq: {difference:.4f}")
    
    if difference > 0.1:
        print("Obnarujeni otkloneniya v povedenii. Vozmojno, vvodil drugoy chelovek")
    else:
        print("Vvod sootvetstvuet isxodnomu polzovatelyu")
else:
    print("Xato: Matn kiritilmadi!")

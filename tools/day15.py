"""Day 15 reels (verbs). Usage: python3 day15.py w|d OUTBASE  (HOLA_WORK set)."""
import sys
import reels

W = dict(file="reel_day15_words", title1="أفعال أساسية", title2="بالإسباني! 💬",
         cta="كمّل في الكومنتات:<br><span class='ltr'>Quiero aprender ___</span>",
         words=[
 dict(tag="الفعل الأول", es="Soy", size=270, pron="سُوي", mean="أنا (أكون)", pill="من الفعل ser",
      note="للاسم والجنسية والمهنة", say="Soy", example="Soy egipcio."),
 dict(tag="الفعل التاني", es="Tengo", size=270, pron="تِنْغُو", mean="عندي", pill="من الفعل tener",
      note="الـ g قبل o = غ", say="Tengo", example="Tengo un hermano."),
 dict(tag="الفعل التالت", es="Voy", size=270, pron="بُوي", mean="أنا رايح", pill="من الفعل ir",
      note="الـ v = ب", say="Voy", example="Voy al trabajo."),
 dict(tag="الفعل الرابع", es="Quiero", size=250, pron="كْيِيرُو", mean="أنا عايز", pill="من الفعل querer",
      note="qu = ك", say="Quiero", example="Quiero un café."),
 ],
 recap=[("أنا", "Soy"), ("عندي", "Tengo"), ("رايح", "Voy"), ("عايز", "Quiero")],
 q_ar="«عندي» بالإسباني؟", q_right="Tengo.", q_wrong="Voy.")

D = dict(file="reel_day15_dialogo", tag="محادثة اليوم", title1="محادثة اليوم", title2="سارة وبابلو 💬",
         cta="قول جملة بـ Quiero<br>في الكومنتات",
         lines=[
 dict(name="سارة", side="l", voice="ef_dora", es="¿Adónde vas?", ar="رايح فين؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Voy a la universidad.", ar="رايح الجامعة."),
 dict(name="سارة", side="l", voice="ef_dora", es="¿Tienes tiempo después?", ar="عندك وقت بعدها؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Sí, tengo tiempo.", ar="أيوه، عندي وقت."),
 dict(name="سارة", side="l", voice="ef_dora", es="¿Quieres un café?", ar="عايز قهوة؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Sí, quiero un café.", ar="أيوه، عايز قهوة."),
 ])

if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else "out"
    if sys.argv[1] == "w":
        print(reels.word_reel(W, f"{out}/words"))
    else:
        print(reels.dialog_reel(D, f"{out}/dialog"))

"""Day 16 reels. Usage: python3 day16.py w|d OUTBASE  (HOLA_WORK set)."""
import sys
import reels

W = dict(file="reel_day16_words", title1="الساعة", title2="بالإسباني! ⏰",
         cta="اكتب في الكومنتات:<br><span class='ltr'>Me levanto a las ___</span>",
         words=[
 dict(tag="الكلمة الأولى", es="La hora", size=230, pron="لا أُورا", mean="الساعة (الوقت)", pill="¿Qué hora es? = الساعة كام؟",
      note="الـ h في الإسباني ما بتتنطقش", say="La hora", example="¿Qué hora es?"),
 dict(tag="الكلمة التانية", es="Y media", size=230, pron="إي مِيدْيا", mean="ونص", pill="Son las tres y media",
      note="الـ y هنا = و", say="Y media", example="Son las tres y media."),
 dict(tag="الكلمة التالتة", es="Y cuarto", size=230, pron="إي كُوارْتُو", mean="وربع", pill="Son las dos y cuarto",
      note="cuarto = ربع", say="Y cuarto", example="Son las dos y cuarto."),
 dict(tag="الكلمة الرابعة", es="Menos cuarto", size=150, pron="مِينُوس كُوارْتُو", mean="إلا ربع", pill="Son las cinco menos cuarto",
      note="menos = ناقص", say="Menos cuarto", example="Son las cinco menos cuarto."),
 ],
 recap=[("الساعة", "La hora"), ("ونص", "Y media"), ("وربع", "Y cuarto"), ("إلا ربع", "Menos cuarto")],
 q_ar="«ونص» بالإسباني؟", q_right="Y media.", q_wrong="Y cuarto.")

D = dict(file="reel_day16_dialogo", tag="محادثة اليوم", title1="محادثة اليوم", title2="سارة وبابلو ⏰",
         cta="قول بتصحى الساعة كام<br>في الكومنتات",
         lines=[
 dict(name="سارة", side="l", voice="ef_dora", es="¿Qué hora es?", ar="الساعة كام؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Son las tres y media.", ar="الساعة تلاتة ونص."),
 dict(name="سارة", side="l", voice="ef_dora", es="¿A qué hora es la clase?", ar="المحاضرة الساعة كام؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="A las cuatro.", ar="الساعة أربعة."),
 dict(name="سارة", side="l", voice="ef_dora", es="Entonces tenemos tiempo.", ar="يبقى معانا وقت."),
 dict(name="بابلو", side="r", voice="em_alex", es="Sí, vamos a tomar un café.", ar="أيوه، يلا نشرب قهوة."),
 ])

if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else "out"
    if sys.argv[1] == "w":
        print(reels.word_reel(W, f"{out}/words"))
    else:
        print(reels.dialog_reel(D, f"{out}/dialog"))

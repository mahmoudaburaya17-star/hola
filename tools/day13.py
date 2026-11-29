"""Day 13 reels (days). Usage: python3 day13.py w|d OUTBASE  (HOLA_WORK set)."""
import sys
import reels

W = dict(file="reel_day13_words", title1="أيام الأسبوع", title2="بالإسباني! 📅",
         cta="اكتب في الكومنتات:<br><span class='ltr'>Mi día favorito es ___</span>",
         words=[
 dict(tag="الكلمة الأولى", es="Lunes", size=270, pron="لُونِيس", mean="الإثنين", pill="أول يوم في الأسبوع في إسبانيا",
      note="كلها بحرف صغير", say="Lunes", example="El lunes trabajo."),
 dict(tag="الكلمة التانية", es="Martes", size=250, pron="مَارْتِيس", mean="الثلاثاء", pill="<span class='ltr'>el martes</span> = يوم الثلاثاء",
      note="الـ s الأخيرة = س", say="Martes", example="El martes estudio."),
 dict(tag="الكلمة التالتة", es="Miércoles", size=170, pron="مِيِيرْكُولِيس", mean="الأربعاء", pill="فيها نبرة على الـ é",
      note="الـ c قبل o = ك", say="Miércoles", example="El miércoles descanso."),
 dict(tag="الكلمة الرابعة", es="Jueves", size=250, pron="خُوِيبِيس", mean="الخميس", pill="الـ j = خ",
      note="الـ v = ب", say="Jueves", example="El jueves hablo español."),
 ],
 recap=[("الإثنين", "Lunes"), ("الثلاثاء", "Martes"), ("الأربعاء", "Miércoles"), ("الخميس", "Jueves")],
 q_ar="«الخميس» بالإسباني؟", q_right="Jueves.", q_wrong="Martes.")

D = dict(file="reel_day13_dialogo", tag="محادثة اليوم", title1="محادثة اليوم", title2="سارة وبابلو 📅",
         cta="قول يومك المفضل<br>بالإسباني في الكومنتات",
         lines=[
 dict(name="سارة", side="l", voice="ef_dora", es="¿Qué día es hoy?", ar="النهاردة إيه؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Hoy es lunes.", ar="النهاردة الإثنين."),
 dict(name="سارة", side="l", voice="ef_dora", es="¿Tienes clase mañana?", ar="عندك محاضرة بكرة؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Sí, mañana es martes y tengo clase.", ar="أيوه، بكرة الثلاثاء وعندي محاضرة."),
 dict(name="سارة", side="l", voice="ef_dora", es="Yo trabajo de lunes a viernes.", ar="أنا بشتغل من الإثنين للجمعة."),
 dict(name="بابلو", side="r", voice="em_alex", es="El fin de semana descansamos.", ar="في نهاية الأسبوع بنرتاح."),
 ])

if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else "out"
    if sys.argv[1] == "w":
        print(reels.word_reel(W, f"{out}/words"))
    else:
        print(reels.dialog_reel(D, f"{out}/dialog"))

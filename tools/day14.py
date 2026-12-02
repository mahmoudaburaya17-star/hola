"""Day 14 reels (months). Usage: python3 day14.py w|d OUTBASE  (HOLA_WORK set)."""
import sys
import reels

W = dict(file="reel_day14_words", title1="شهور السنة", title2="بالإسباني! 🗓️",
         cta="اكتب في الكومنتات:<br><span class='ltr'>Mi cumpleaños es en ___</span>",
         words=[
 dict(tag="الكلمة الأولى", es="Enero", size=270, pron="إينِيرُو", mean="يناير", pill="أول شهر في السنة",
      note="الـ r بين حرفين = رّ خفيفة", say="Enero", example="Enero es frío."),
 dict(tag="الكلمة التانية", es="Marzo", size=270, pron="مَارْثُو", mean="مارس", pill="الـ z = ث في إسبانيا",
      note="الـ z = ث", say="Marzo", example="Marzo es primavera."),
 dict(tag="الكلمة التالتة", es="Junio", size=270, pron="خُونْيُو", mean="يونيو", pill="الـ j = خ",
      note="الـ j = خ", say="Junio", example="Junio es verano."),
 dict(tag="الكلمة الرابعة", es="Diciembre", size=190, pron="دِيثِيمْبْرِي", mean="ديسمبر", pill="الـ c قبل i = ث",
      note="الـ c قبل i = ث", say="Diciembre", example="Diciembre es el último mes."),
 ],
 recap=[("يناير", "Enero"), ("مارس", "Marzo"), ("يونيو", "Junio"), ("ديسمبر", "Diciembre")],
 q_ar="«مارس» بالإسباني؟", q_right="Marzo.", q_wrong="Mayo.")

D = dict(file="reel_day14_dialogo", tag="محادثة اليوم", title1="محادثة اليوم", title2="سارة وبابلو 🗓️",
         cta="قول شهر عيد ميلادك<br>بالإسباني في الكومنتات",
         lines=[
 dict(name="سارة", side="l", voice="ef_dora", es="¿En qué mes estamos?", ar="إحنا في أنهي شهر؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Estamos en diciembre.", ar="إحنا في ديسمبر."),
 dict(name="سارة", side="l", voice="ef_dora", es="¿Cuándo es tu cumpleaños?", ar="إمتى عيد ميلادك؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Mi cumpleaños es en marzo.", ar="عيد ميلادي في مارس."),
 dict(name="سارة", side="l", voice="ef_dora", es="El mío es en junio.", ar="وأنا في يونيو."),
 dict(name="بابلو", side="r", voice="em_alex", es="¡Qué bien! Vamos a celebrar.", ar="حلو! هنحتفل مع بعض."),
 ])

if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else "out"
    if sys.argv[1] == "w":
        print(reels.word_reel(W, f"{out}/words"))
    else:
        print(reels.dialog_reel(D, f"{out}/dialog"))

"""Day 17 reels. Usage: python3 day17.py w|d OUTBASE  (HOLA_WORK set)."""
import sys
import reels

W = dict(file="reel_day17_words", title1="أماكن في المدينة", title2="بالإسباني! 🏙️",
         cta="اكتب في الكومنتات:<br><span class='ltr'>Mi lugar favorito es ___</span>",
         words=[
 dict(tag="الكلمة الأولى", es="Banco", size=270, pron="بَانْكُو", mean="البنك", pill="<span class='ltr'>el banco</span>",
      note="الـ c قبل o = ك", say="Banco", example="El banco está cerca."),
 dict(tag="الكلمة التانية", es="Hospital", size=220, pron="أُوسْبِيتَال", mean="المستشفى", pill="<span class='ltr'>el hospital</span>",
      note="الـ h ما بتتنطقش", say="Hospital", example="El hospital está lejos."),
 dict(tag="الكلمة التالتة", es="Farmacia", size=220, pron="فَارْمَاثْيَا", mean="الصيدلية", pill="<span class='ltr'>la farmacia</span>",
      note="الـ c قبل i = ث", say="Farmacia", example="La farmacia está aquí."),
 dict(tag="الكلمة الرابعة", es="Restaurante", size=170, pron="رِيسْتَاوْرَانْتِي", mean="المطعم", pill="<span class='ltr'>el restaurante</span>",
      note="الـ r في أول الكلمة = رّ قوية", say="Restaurante", example="El restaurante es bueno."),
 ],
 recap=[("البنك", "Banco"), ("المستشفى", "Hospital"), ("الصيدلية", "Farmacia"), ("المطعم", "Restaurante")],
 q_ar="«الصيدلية» بالإسباني؟", q_right="Farmacia.", q_wrong="Banco.")

D = dict(file="reel_day17_dialogo", tag="محادثة اليوم", title1="محادثة اليوم", title2="سارة وبابلو 🏙️",
         cta="قول مكانك المفضل<br>بالإسباني في الكومنتات",
         lines=[
 dict(name="سارة", side="l", voice="ef_dora", es="Perdona, ¿dónde está la farmacia?", ar="لو سمحت، فين الصيدلية؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Está cerca, a la derecha.", ar="قريبة، على اليمين."),
 dict(name="سارة", side="l", voice="ef_dora", es="¿Y el banco?", ar="والبنك؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="El banco está lejos.", ar="البنك بعيد."),
 dict(name="سارة", side="l", voice="ef_dora", es="Muchas gracias.", ar="شكراً جزيلاً."),
 dict(name="بابلو", side="r", voice="em_alex", es="De nada.", ar="العفو."),
 ])

if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else "out"
    if sys.argv[1] == "w":
        print(reels.word_reel(W, f"{out}/words"))
    else:
        print(reels.dialog_reel(D, f"{out}/dialog"))

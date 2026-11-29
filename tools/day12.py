"""Day 12 reels (food). Usage: python3 day12.py w|d OUTBASE  (HOLA_WORK set)."""
import sys
import reels

W = dict(file="reel_day12_words", title1="فطارك", title2="بالإسباني! ☕",
         cta="اكتب في الكومنتات:<br><span class='ltr'>Quiero ___</span>",
         words=[
 dict(tag="الكلمة الأولى", es="Pan", size=300, pron="بَان", mean="عيش", pill="<span class='ltr'>el pan</span> = العيش",
      note="الـ p = ب", say="Pan", example="Quiero pan."),
 dict(tag="الكلمة التانية", es="Agua", size=270, pron="أَغْوَا", mean="مياه", pill="مؤنثة لكن: <span class='ltr'>el agua</span>",
      note="الـ gu قبل a = غْو", say="Agua", example="Quiero agua."),
 dict(tag="الكلمة التالتة", es="Leche", size=250, pron="لِيتْشي", mean="لبن", pill="<span class='ltr'>la leche</span> = اللبن",
      note="الـ ch = تش", say="Leche", example="Un café con leche."),
 dict(tag="الكلمة الرابعة", es="Zumo", size=270, pron="ثُومو", mean="عصير", pill="في أمريكا اللاتينية: <span class='ltr'>jugo</span>",
      note="الـ z = ث في إسبانيا", say="Zumo", example="Zumo de naranja."),
 ],
 recap=[("عيش", "Pan"), ("مياه", "Agua"), ("لبن", "Leche"), ("عصير", "Zumo")],
 q_ar="«لبن» بالإسباني؟", q_right="Leche.", q_wrong="Agua.")

D = dict(file="reel_day12_dialogo", tag="محادثة اليوم", title1="محادثة اليوم", title2="سارة وبابلو ☕",
         cta="اطلب فطارك<br>بالإسباني في الكومنتات",
         lines=[
 dict(name="سارة", side="l", voice="ef_dora", es="Buenos días. ¿Quieres desayunar?", ar="صباح الخير. تحب تفطر؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Sí, quiero pan y un café con leche.", ar="أيوه، عايز عيش وقهوة بلبن."),
 dict(name="سارة", side="l", voice="ef_dora", es="¿Quieres también zumo de naranja?", ar="وعصير برتقال كمان؟"),
 dict(name="بابلو", side="r", voice="em_alex", es="Sí, por favor. Tengo mucha hambre.", ar="أيوه لو سمحت. أنا جعان أوي."),
 dict(name="سارة", side="l", voice="ef_dora", es="Aquí tienes. ¡Buen provecho!", ar="اتفضل. بالهنا والشفا!"),
 dict(name="بابلو", side="r", voice="em_alex", es="Gracias.", ar="شكرًا."),
 ])

if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else "out"
    if sys.argv[1] == "w":
        print(reels.word_reel(W, f"{out}/words"))
    else:
        print(reels.dialog_reel(D, f"{out}/dialog"))

"""Images for week 3 text posts. Usage: python3 week03.py OUTDIR [day ...]

Writes OUTDIR/day-NN/{lesson-N,carousel-N,words,quiz}.png (1080x1080).
Day 1's lesson/carousel/words already exist in media/day-01; only its quiz is generated here.
"""
import sys
from postimg import cover, rows, cards, word, pair, quiz, render

L = "<span class='ltr'>{}</span>"
def lt(x): return L.format(x)


DAYS = {}
DAYS[12] = {
 "lesson-1": cover("فطارك", "بالإسباني", "", "El desayuno"),
 "lesson-2": cards("اطلب فطارك", [("Quiero pan y un café con leche.", "عايز عيش وقهوة بلبن"), ("Tengo hambre.", "أنا جعان")],
                   f"{lt('Quiero')} = عايز · {lt('Tengo sed')} = أنا عطشان"),
 "lesson-3": rows("أكل ومشروبات", [("العيش", "el pan"), ("المياه", "el agua"), ("اللبن", "la leche"),
                                   ("العصير", "el zumo")]),
 "lesson-4": cards("نصايح", [("el agua fría", "agua مؤنثة بس بنقول el"), ("zumo = jugo", "zumo في إسبانيا")],
                   f"{lt('tener hambre')} = جعان · {lt('tener sed')} = عطشان"),
 "carousel-1": cover("الأكل والمشروبات", "بالإسباني", "", "اسحب ←"),
 "carousel-2": rows("1", [("العيش", "el pan"), ("المياه", "el agua")]),
 "carousel-3": rows("2", [("اللبن", "la leche"), ("القهوة", "el café")]),
 "carousel-4": rows("3", [("العصير", "el zumo"), ("الفطار", "el desayuno")]),
 "carousel-5": cards("حاجتك إيه؟", [("Tengo hambre.", "أنا جعان"), ("Tengo sed.", "أنا عطشان")], ""),
 "carousel-6": cover(lt("Quiero ___"), "", "", "اكتب فطارك المفضل في الكومنتات"),
 "words": rows("كلمات اليوم", [("العيش", "Pan"), ("المياه", "Agua"), ("اللبن", "Leche"), ("القهوة", "Café"),
                               ("العصير", "Zumo"), ("الفطار", "Desayuno")]),
 "quiz": quiz("«لبن» بالإسباني؟", [("A", "Agua"), ("B", "Leche"), ("C", "Pan")]),
}

DAYS[13] = {
 "lesson-1": cover("أيام الأسبوع", "بالإسباني", "", "Los días de la semana"),
 "lesson-2": cards("اسأل عن اليوم", [("¿Qué día es hoy?", "النهاردة إيه؟"), ("Hoy es lunes.", "النهاردة الإثنين")],
                   f"{lt('hoy')} = النهاردة · {lt('mañana')} = بكرة"),
 "lesson-3": rows("أول 4 أيام", [("الإثنين", "lunes"), ("الثلاثاء", "martes"), ("الأربعاء", "miércoles"),
                                 ("الخميس", "jueves")]),
 "lesson-4": rows("باقي الأسبوع", [("الجمعة", "viernes"), ("السبت", "sábado"), ("الأحد", "domingo")],
                  "الأسبوع في إسبانيا بيبدأ يوم الإثنين، وأسماء الأيام بحرف صغير"),
 "carousel-1": cover("أيام الأسبوع", "بالإسباني", "", "اسحب ←"),
 "carousel-2": rows("1", [("الإثنين", "lunes"), ("الثلاثاء", "martes")]),
 "carousel-3": rows("2", [("الأربعاء", "miércoles"), ("الخميس", "jueves")]),
 "carousel-4": rows("3", [("الجمعة", "viernes"), ("السبت", "sábado")]),
 "carousel-5": cards("يوم إجازتك", [("el domingo", "يوم الأحد"), ("el fin de semana", "نهاية الأسبوع")],
                     f"{lt('el')} قبل اسم اليوم = في يوم كذا: {lt('el lunes')}"),
 "carousel-6": cover(lt("Mi día favorito"), lt("es ___"), "", "اكتب يومك المفضل في الكومنتات"),
 "words": rows("كلمات اليوم", [("الإثنين", "Lunes"), ("الثلاثاء", "Martes"), ("الأربعاء", "Miércoles"),
                               ("الخميس", "Jueves"), ("الجمعة", "Viernes"), ("السبت", "Sábado"), ("الأحد", "Domingo")]),
 "quiz": quiz("«الجمعة» بالإسباني؟", [("A", "Jueves"), ("B", "Viernes"), ("C", "Sábado")]),
}

DAYS[14] = {
 "lesson-1": cover("شهور السنة", "بالإسباني", "", "Los meses del año"),
 "lesson-2": cards("اسأل عن الشهر", [("¿En qué mes estamos?", "إحنا في أنهي شهر؟"), ("Estamos en diciembre.", "إحنا في ديسمبر")],
                   f"{lt('el mes')} = الشهر · {lt('el año')} = السنة"),
 "lesson-3": rows("أول 6 شهور", [("يناير", "enero"), ("فبراير", "febrero"), ("مارس", "marzo"),
                                 ("أبريل", "abril"), ("مايو", "mayo"), ("يونيو", "junio")]),
 "lesson-4": rows("آخر 6 شهور", [("يوليو", "julio"), ("أغسطس", "agosto"), ("سبتمبر", "septiembre"),
                                 ("أكتوبر", "octubre"), ("نوفمبر", "noviembre"), ("ديسمبر", "diciembre")],
                  "أسماء الشهور بحرف صغير في الإسباني"),
 "carousel-1": cover("شهور السنة", "بالإسباني", "", "اسحب ←"),
 "carousel-2": rows("1", [("يناير", "enero"), ("فبراير", "febrero"), ("مارس", "marzo")]),
 "carousel-3": rows("2", [("أبريل", "abril"), ("مايو", "mayo"), ("يونيو", "junio")]),
 "carousel-4": rows("3", [("يوليو", "julio"), ("أغسطس", "agosto"), ("سبتمبر", "septiembre")]),
 "carousel-5": rows("4", [("أكتوبر", "octubre"), ("نوفمبر", "noviembre"), ("ديسمبر", "diciembre")]),
 "carousel-6": cover(lt("Mi cumpleaños es en ___"), "", "", "اكتب شهر عيد ميلادك في الكومنتات"),
 "words": rows("كلمات اليوم", [("يناير", "Enero"), ("مارس", "Marzo"), ("يونيو", "Junio"),
                               ("سبتمبر", "Septiembre"), ("نوفمبر", "Noviembre"), ("ديسمبر", "Diciembre")]),
 "quiz": quiz("«مارس» بالإسباني؟", [("A", "Mayo"), ("B", "Marzo"), ("C", "Junio")]),
}

DAYS[15] = {
 "lesson-1": cover("أفعال أساسية", "بالإسباني", "", "Verbos básicos"),
 "lesson-2": rows("ser = يكون", [("أنا", "yo soy"), ("إنت", "tú eres"), ("هو / هي", "él / ella es")],
                  "نستخدمه للاسم والجنسية والمهنة"),
 "lesson-3": rows("tener = عنده", [("أنا عندي", "yo tengo"), ("إنت عندك", "tú tienes"), ("هو عنده", "él tiene")],
                  "Tengo hambre = أنا جعان"),
 "lesson-4": rows("ir = يروح", [("أنا بروح", "yo voy"), ("إنت بتروح", "tú vas"), ("هو بيروح", "él va")],
                  "Voy a casa = أنا رايح البيت"),
 "carousel-1": cover("أفعال أساسية", "بالإسباني", "", "اسحب ←"),
 "carousel-2": rows("ser", [("أنا مصري", "Soy egipcio"), ("إنت طالب", "Eres estudiante")]),
 "carousel-3": rows("tener", [("عندي أخ", "Tengo un hermano"), ("عندك وقت؟", "¿Tienes tiempo?")]),
 "carousel-4": rows("ir", [("رايح الشغل", "Voy al trabajo"), ("رايح فين؟", "¿Adónde vas?")]),
 "carousel-5": rows("querer", [("عايز قهوة", "Quiero un café"), ("عايز إيه؟", "¿Qué quieres?")]),
 "carousel-6": cover(lt("Quiero aprender ___"), "", "", "كمّل الجملة في الكومنتات"),
 "words": rows("كلمات اليوم", [("أنا", "Yo"), ("إنت", "Tú"), ("يكون", "Ser"), ("عنده", "Tener"),
                               ("يروح", "Ir"), ("يريد", "Querer")]),
 "quiz": quiz("«أنا عندي» بالإسباني؟", [("A", "Soy"), ("B", "Tengo"), ("C", "Voy")]),
}

DAYS[16] = {
 "lesson-1": cover("الساعة", "بالإسباني", "", "La hora"),
 "lesson-2": cards("اسأل عن الساعة", [("¿Qué hora es?", "الساعة كام؟"), ("Es la una.", "الساعة واحدة")],
                   f"الواحدة: {lt('Es la una')} · غيرها: {lt('Son las ...')}"),
 "lesson-3": rows("أمثلة", [("الساعة اتنين", "Son las dos"), ("الساعة تلاتة", "Son las tres"),
                            ("الساعة خمسة", "Son las cinco")]),
 "lesson-4": rows("الدقايق", [("ونص", "y media"), ("وربع", "y cuarto"), ("إلا ربع", "menos cuarto")],
                  "Son las tres y media = الساعة تلاتة ونص"),
 "carousel-1": cover("الساعة", "بالإسباني", "", "اسحب ←"),
 "carousel-2": rows("1", [("الساعة كام؟", "¿Qué hora es?"), ("الساعة واحدة", "Es la una")]),
 "carousel-3": rows("2", [("الساعة اتنين", "Son las dos"), ("الساعة تلاتة", "Son las tres")]),
 "carousel-4": rows("3", [("ونص", "y media"), ("وربع", "y cuarto"), ("إلا ربع", "menos cuarto")]),
 "carousel-5": rows("4", [("الصبح", "de la mañana"), ("العصر / المغرب", "de la tarde"), ("بالليل", "de la noche")]),
 "carousel-6": cover(lt("Me levanto a las ___"), "", "", "قول بتصحى الساعة كام في الكومنتات"),
 "words": rows("كلمات اليوم", [("الساعة", "La hora"), ("ونص", "Y media"), ("وربع", "Y cuarto"),
                               ("إلا ربع", "Menos cuarto"), ("الصبح", "Mañana"), ("بالليل", "Noche")]),
 "quiz": quiz("«ونص» بالإسباني؟", [("A", "y cuarto"), ("B", "y media"), ("C", "menos cuarto")]),
}

DAYS[17] = {
 "lesson-1": cover("أماكن في المدينة", "بالإسباني", "", "Lugares de la ciudad"),
 "lesson-2": cards("اسأل عن مكان", [("¿Dónde está la farmacia?", "فين الصيدلية؟"), ("Está cerca.", "قريبة")],
                   f"{lt('cerca')} = قريب · {lt('lejos')} = بعيد"),
 "lesson-3": rows("أماكن", [("البنك", "el banco"), ("المستشفى", "el hospital"), ("الصيدلية", "la farmacia")]),
 "lesson-4": rows("أماكن تانية", [("السوبر ماركت", "el supermercado"), ("المطعم", "el restaurante"),
                                  ("المدرسة", "la escuela")], "el للمذكر · la للمؤنث"),
 "carousel-1": cover("أماكن في المدينة", "بالإسباني", "", "اسحب ←"),
 "carousel-2": rows("1", [("البنك", "el banco"), ("المستشفى", "el hospital")]),
 "carousel-3": rows("2", [("الصيدلية", "la farmacia"), ("المدرسة", "la escuela")]),
 "carousel-4": rows("3", [("السوبر ماركت", "el supermercado"), ("المطعم", "el restaurante")]),
 "carousel-5": rows("4", [("قريب", "cerca"), ("بعيد", "lejos"), ("على اليمين", "a la derecha")]),
 "carousel-6": cover(lt("Mi lugar favorito es ___"), "", "", "اكتب مكانك المفضل في الكومنتات"),
 "words": rows("كلمات اليوم", [("البنك", "Banco"), ("المستشفى", "Hospital"), ("الصيدلية", "Farmacia"),
                               ("المطعم", "Restaurante"), ("قريب", "Cerca"), ("بعيد", "Lejos")]),
 "quiz": quiz("«الصيدلية» بالإسباني؟", [("A", "Banco"), ("B", "Hospital"), ("C", "Farmacia")]),
}

if __name__ == "__main__":
    out = sys.argv[1]
    days = [int(x) for x in sys.argv[2:]] or sorted(DAYS)
    for d in days:
        render(DAYS[d], f"{out}/day-{d:02d}")
        print("day", d, len(DAYS[d]), "images")

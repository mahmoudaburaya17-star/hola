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

if __name__ == "__main__":
    out = sys.argv[1]
    days = [int(x) for x in sys.argv[2:]] or sorted(DAYS)
    for d in days:
        render(DAYS[d], f"{out}/day-{d:02d}")
        print("day", d, len(DAYS[d]), "images")

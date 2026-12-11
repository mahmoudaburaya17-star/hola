"""Hook-style reels. Usage: python3 hooks.py N OUTBASE (HOLA_WORK set). N = index in HOOKS."""
import sys, reels
def P(i, es, pron, mean, say=None, size=100):
    return dict(tag=f"جملة {i}", es=es, pron=pron, mean=mean, say=say or es, size=size)
HOOKS = {
1: dict(file="hook_cafe", hook="أول 3 جمل تطلب بيهم في أي كافيه في إسبانيا ☕", hook_es="", cta="إنت بتطلب إيه في الكافيه؟<br>اكتب في الكومنتات:<br><span class='ltr'>Quiero un ___</span>",
   phrases=[P(1,"Quiero un café, por favor.","كْيِيرُو أُون كَافِيه، بُور فَابُور","عايز قهوة من فضلك",size=92),
            P(2,"Una mesa para dos.","أُونَا مِيسَا بَارَا دُوس","ترابيزة لاتنين",size=100),
            P(3,"La cuenta, por favor.","لَا كُوِينْتَا، بُور فَابُور","الحساب لو سمحت",size=100)]),
2: dict(file="hook_tengo", hook="غلطة بيقع فيها أغلب المصريين لما يقولوا سنهم 😬", hook_es="<span style='color:#E8604C'>❌ Yo soy 20 años</span>", cta="عندك كام سنة؟<br>اكتب بالإسباني:<br><span class='ltr'>Tengo ___ años</span>",
   phrases=[P(1,"Tengo veinte años.","تِنْغُو بِيِينْتِي أَنْيُوس","عندي 20 سنة ✓",size=96),
            P(2,"Tengo hambre.","تِنْغُو أَمْبْرِي","أنا جعان",size=110),
            P(3,"Tengo sed.","تِنْغُو سِيد","أنا عطشان",size=120)]),
3: dict(file="hook_aeropuerto", hook="وصلت مطار مدريد وتايه؟ 3 جمل تنقذك ✈️", hook_es="", cta="سافرت إسبانيا قبل كده؟<br>قولنا في الكومنتات!",
   phrases=[P(1,"¿Dónde está la salida?","دُونْدِي إِسْتَا لَا سَالِيدَا","فين المخرج؟",size=92),
            P(2,"Mi maleta no está.","مِي مَالِيتَا نُو إِسْتَا","شنطتي مش موجودة",size=100),
            P(3,"Necesito ayuda, por favor.","نِيثِيسِيتُو أَيُودَا، بُور فَابُور","محتاج مساعدة لو سمحت",size=88)]),
4: dict(file="hook_direcciones", hook="تدوّر على حاجة في شارع إسباني؟ اسأل كده 🧭", hook_es="", cta="هتسأل عن إيه؟<br>اكتب:<br><span class='ltr'>¿Dónde está ___?</span>",
   phrases=[P(1,"¿Dónde está el baño?","دُونْدِي إِسْتَا إِل بَانْيُو","فين الحمّام؟",size=96),
            P(2,"A la derecha.","أَ لَا دِيرِيتْشَا","على اليمين",size=116),
            P(3,"Todo recto.","تُودُو رِيكْتُو","على طول",size=120)]),
5: dict(file="hook_saludos", hook="غلط تقول Hola طول اليوم! ⏰ قول كده حسب الوقت", hook_es="", cta="إحنا دلوقتي في أنهي وقت؟<br>اكتب التحية الصح:",
   phrases=[P(1,"Buenos días","بُوِينُوس دِيَاس","صباح الخير",size=120),
            P(2,"Buenas tardes","بُوِيناس تَارْدِيس","مساء الخير (بعد الضهر)",size=120),
            P(3,"Buenas noches","بُوِيناس نُوتْشِيس","مساء الخير / تصبح على خير",size=120)]),
}
if __name__ == "__main__":
    n = int(sys.argv[1]); out = sys.argv[2]
    print(reels.hook_reel(HOOKS[n], f"{out}/hook{n}"))

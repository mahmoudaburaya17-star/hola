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
6: dict(file="hook_presentarse", hook="هتتعرف على حد جديد؟ قول كده 👋", hook_es="", cta="عرّفنا بنفسك بالإسباني!<br>اكتب:<br><span class='ltr'>Me llamo ___</span>",
   phrases=[P(1,"Me llamo Ahmed.","مِي يَامُو أَحْمَد","اسمي أحمد",size=110),
            P(2,"Mucho gusto.","مُوتْشُو غُوسْتُو","تشرفنا",size=120),
            P(3,"Soy de Egipto.","سُوي دِي إِخِيبْتُو","أنا من مصر",size=110)]),
7: dict(file="hook_compras", hook="ما تدفعش أكتر من اللازم في إسبانيا 💸", hook_es="", cta="إيه أغلى حاجة اشتريتها؟<br>احكي في الكومنتات!",
   phrases=[P(1,"¿Cuánto cuesta?","كُوانْتُو كُوِيسْتَا","بكام ده؟",size=120),
            P(2,"Es muy caro.","إِس مُوي كَارُو","ده غالي قوي",size=120),
            P(3,"¿Tiene otro color?","تْيِينِي أُوتْرُو كُولُور","عندك لون تاني؟",size=100)]),
8: dict(file="hook_muy", hook="غلطة شائعة جداً.. قول كده بدلها 😬", hook_es="<span style='color:#E8604C'>❌ Mucho bueno</span>", cta="كمّل بالإسباني:<br><span class='ltr'>Estoy muy ___</span>",
   phrases=[P(1,"Muy bueno","مُوي بُوِينُو","حلو قوي ✓",size=130),
            P(2,"Muy cansado","مُوي كَانْسَادُو","تعبان قوي",size=130),
            P(3,"Mucho trabajo","مُوتْشُو تْرَابَاخُو","شغل كتير",size=120)]),
9: dict(file="hook_emergencia", hook="لو احتجت مساعدة في إسبانيا 🚑 احفظ دول", hook_es="", cta="احفظت الجمل؟<br>اكتب:<br><span class='ltr'>Necesito ayuda</span>",
   phrases=[P(1,"Estoy perdido.","إِسْتُويْ بِيرْدِيدُو","أنا تايه",size=120),
            P(2,"Necesito un médico.","نِيثِيسِيتُو أُون مِيدِيكُو","محتاج دكتور",size=100),
            P(3,"Me duele la cabeza.","مِي دُوِيلِي لَا كَابِيثَا","راسي بتوجعني",size=100)]),
10: dict(file="hook_cortesia", hook="3 كلمات تخليك مؤدب في أي مكان في إسبانيا 🙏", hook_es="", cta="أنهي كلمة بتستخدمها أكتر؟<br>اكتبها في الكومنتات!",
   phrases=[P(1,"Gracias","غْرَاثْيَاس","شكراً",size=140),
            P(2,"Perdón","بِيرْدُون","آسف / معلش",size=140),
            P(3,"Con permiso","كُون بِيرْمِيسُو","بعد إذنك",size=130)]),
}
if __name__ == "__main__":
    n = int(sys.argv[1]); out = sys.argv[2]
    print(reels.hook_reel(HOOKS[n], f"{out}/hook{n}"))

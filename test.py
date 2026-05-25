import streamlit as st

# Kişilik testinin başlığı
st.title("Profesyonel Hayatta Kişilik Özelliklerini Belirleme Testi")

# Sorular
questions = [
    "Problemleri çözmek için mantıklı bir yaklaşım benimserim.",
    "Başkalarının duygularını anlama konusunda yetenekliyim.",
    "Yeni fikirler geliştirmekten hoşlanırım.",
    "Plan yapmayı ve düzenli olmayı severim.",
    "Detaylara dikkat ederim.",
    "İnsanlarla iyi iletişim kurabilirim.",
    "Risk almaktan çekinmem.",
    "Zamanımı iyi yönetirim.",
    "Analiz yapmayı severim.",
    "Duygusal durumları anlamak benim için kolaydır.",
    "Yaratıcı projelerde yer almayı tercih ederim.",
    "Günlük işlerimi planlı bir şekilde yaparım."
]

# Kullanıcıdan cevapları alma
responses = []
for question in questions:
    response = st.slider(question, 1, 5)
    responses.append(response)

# Puan hesaplama
analitik_score = responses[0] + responses[4] + responses[8]
duygusal_score = responses[1] + responses[5] + responses[9]
yaratıcı_score = responses[2] + responses[6] + responses[10]
organize_score = responses[3] + responses[7] + responses[11]

# Sonuçları gösterme
if st.button("Sonuçları Göster"):
    max_score = max(analitik_score, duygusal_score, yaratıcı_score, organize_score)
    if max_score == analitik_score:
        st.write("Kişilik Tipiniz: Düşünen (Analitik)")
        st.write("Özellikler: Mantıklı ve analitik bir düşünce yapısına sahipsiniz. Detaylara dikkat eder ve problemleri çözmek için mantıklı bir yaklaşım benimserisiniz. Eleştirel düşünme yeteneğinizle, karmaşık durumları analiz edebilir ve etkili çözümler üretebilirsiniz.")
    elif max_score == duygusal_score:
        st.write("Kişilik Tipiniz: Duygusal (Empatik)")
        st.write("Özellikler: Duygusal zekanız yüksek ve başkalarının duygularını anlama konusunda yeteneklisiniz. İletişim becerileriniz güçlü ve insanlarla iyi ilişkiler kurma konusunda başarılısınız. İşbirliği yapmayı ve empati göstermeyi önemsiyorsunuz.")
    elif max_score == yaratıcı_score:
        st.write("Kişilik Tipiniz: Yaratan (Yenilikçi)")
        st.write("Özellikler: Yaratıcı düşünme yeteneğinizle dikkat çekiyorsunuz. Yenilikçi fikirler geliştirmekten hoşlanıyor ve risk almaktan çekinmiyorsunuz. Farklı bakış açıları geliştirerek, sıradanın dışına çıkmayı başarıyorsunuz.")
    else:
        st.write("Kişilik Tipiniz: Organize (Planlayıcı)")
        st.write("Özellikler: Planlama ve organizasyon becerileriniz oldukça yüksek. Disiplinli ve sistematik bir düşünce yapısına sahipsiniz. Zaman yönetimi konusunda başarılısınız ve günlük işlerinizde düzeni sağlamak sizin için önemli.")
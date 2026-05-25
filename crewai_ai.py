from crewai import Crew, Process, LLM
import crewhelper
import os

from dotenv import load_dotenv

load_dotenv()


my_key_openai = os.getenv("openai_apikey")

llm_openai = LLM(
    model="gpt-4o-mini",
    api_key=my_key_openai,  
    temperature=0.2,
)


instructions=f"""Profesyonel hayatta kişilerin karakteristik özelliklerini belirlemekte kullanmak üzere bir kişilik testi geliştir.
Bu testi geliştirirken Big Five, 16 Personalities veya 4 Renk yaklaşımı bilinen ve geniş kabul görmüş yaklaşımlara uyumlu olarak hareket et.
Geliştirdiğin kişilik testi, kişilik tiplerini ve bunların her birinin karakter özelliklerini barındırıyor olmalı.
Her bir kişilik tipini ve karakteri test etmek için sorular yazmalısın. 
Bu soruların yanıtına göre nasıl kullanıcıyı bir tiple ve karakter özellikleriyle bağlantılandıracağına dair bir yönteme karar vermelisin. 
Bu testi yapan kişilere göstermek için her bir kişilik tipinin kısa özet metinleri de olmalı. 
Bu kriterlere uygun olarak kişilik testinin içeriklerini hazırladıktan sonra tüm bu içerikleri içerecek şekilde bir Python Streamlit uygulaması yazmalısın. 
Böylece kullanıcılar bu uygulamayı kullanarak kişilik tiplerini öğrenebilirler. 
Derin bir nefes al ve bu görevleri birer birer yerine getir.
"""


test_expert = crewhelper.test_expert(llm=llm_openai)
software_engineer = crewhelper.software_engineer(llm=llm_openai)
text_consultant = crewhelper.test_consultant(llm=llm_openai)

test_development_task = crewhelper.create_test_task(instructions=instructions , agent=test_expert)
code_task = crewhelper.create_code_task(instructions=instructions , agent=software_engineer)
test_review_task = crewhelper.create_review_task(instructions=instructions , agent=text_consultant)

crew = Crew(
    agents=[
        test_expert , 
        software_engineer,
        text_consultant
    ] ,
    tasks=[
        test_development_task,
        test_review_task,
        code_task
    ] ,
    verbose=True , 
    process=Process.sequential
)

result = crew.kickoff()

print("*" * 100)
print("Iste Sonuclar :")
print("*" * 100)
print("*" * 100)
print(result)


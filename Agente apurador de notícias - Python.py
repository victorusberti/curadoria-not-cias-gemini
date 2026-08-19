import requests
from google import genai


NEWS_API_KEY = "*****"
GEMINI_API_KEY = "*****"

client = genai.Client(api_key=GEMINI_API_KEY)

tema = "Economia Monetária Internacional "


sites_confiaveis = ""


url = f"https://newsapi.org/v2/everything?q={tema}&domains={sites_confiaveis}&language=pt&sortBy=publishedAt&apiKey={NEWS_API_KEY}"

response = requests.get(url).json()
artigos = response.get("articles", [])[:10]


textos_formatados = []
for a in artigos:
    fonte = a.get("source", {}).get("name", "Desconhecido")
    link = a.get("url", "Link indisponível") 
    titulo = a.get("title", "")
    descricao = a.get("description", "")


    textos_formatados.append(f"Fonte: {fonte} | Link: {link} | Título: {titulo} | Resumo: {descricao}")

textos = "\n".join(textos_formatados)


prompt = f"""
Resuma as principais notícias sobre {tema} entre o período dos últimos dias.
Identifique as 10 mais importantes e explique em poucas linhas.

OBRIGATÓRIO: Ao final de cada explicação, você deve colocar o link exato da notícia.
Siga EXATAMENTE este formato de exemplo:
Fonte: https://www.diariodocentrodomundo.com.br/as-mensagens-politicas-que-marcaram-tapete-vermelho-do-oscar/

Notícias brutas para você ler e resumir:
{textos}
"""

resumo = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print(resumo.text)
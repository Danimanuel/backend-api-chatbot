from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
import openai
import requests
from django.conf import settings

# Página inicial
def home(request):
    return HttpResponse("API da Angola Cables rodando 🚀")

# Configuração da OpenAI
openai.api_key = settings.OPENAI_API_KEY

# Função para buscar no Serper
def search_angola_cables(query):
    url = "https://google.serper.dev/search"
    headers = {"X-API-KEY": settings.SERPER_API_KEY}
    payload = {"q": f"Angola Cables {query}"}  # força busca só sobre Angola Cables

    response = requests.post(url, headers=headers, json=payload)
    results = response.json()

    # pega snippets de 3 resultados
    snippets = []
    for item in results.get("organic", [])[:3]:
        snippets.append(item.get("snippet", ""))

    return "\n".join(snippets)

# Endpoint do chatbot
@api_view(['POST'])
def chat(request):
    user = request.data.get("user", "anon")
    text = request.data.get("text")

    if not text:
        return Response({"error": "O campo 'text' é obrigatório"}, status=400)

    # 🔎 Busca no Serper antes de chamar a OpenAI
    search_results = search_angola_cables(text)

    # Monta o prompt com contexto
    completion = openai.chat.completions.create(
           model="gpt-4o-mini",
    messages=[
        {"role": "system",
         
          "content": "Você é um assistente especializado em Angola Cables. Responda apenas sobre os serviços e produtos oferecidos pela empresa."

          "Se o usuário perguntar sobre um  produto em específico, explique esse produto em 3 linhas mas sem da muita volta na explicação "
          "quando dares as respostas organiza segundo as normas da ABNT e faça separação entre titulos e paragráfos quando for titulo neglita e da um espaçamento entre o os titulos e os paragráfos"
          },
        {"role": "user", "content": text}
    ]
    )

    bot_response = completion.choices[0].message.content

    return Response({
        "user": user,
        "text": text,
        "response": bot_response
    })

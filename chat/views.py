from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
import openai
from django.conf import settings

# Página inicial apenas para teste
def home(request):
    return HttpResponse("API Rodando")

# Configuração da chave da OpenAI
openai.api_key = settings.OPENAI_API_KEY

@api_view(['POST'])
def chat(request):
    user = request.data.get("user", "anon")
    text = request.data.get("text")

    # Chamada da API OpenAI
    completion = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Tu és um assistente virtual da empresa Angola Cables. Responda apenas sobre produtos e serviços da empresa."},
            {"role": "user", "content": ("text")}
        ]
    )

    bot_response = completion.choices[0].message.content

    return Response({
        "user": user,
        "text": text,
        "response": bot_response
    })

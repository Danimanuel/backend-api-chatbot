from django.shortcuts import render
import json
from django.http import JsonResponse
from openai import OpenAI
from .models import Conversation
# Create your views here.

client = OpenAI()

def chat(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        user = data.get("user", "Anônimo")
        text = data.get("text", "")

        # Recuperar histórico de usuários
        history = Conversation.obejcts.filter(user=user).order_by("created_at")[:10] # pega últimas 10 mensagens

        #Converter histórico para formato  aceito pelo modelo
        messages = [{"role": "system", "content": "Você é um assistente especializado em Angola Cables."}]
        for conv in history:
            messages.append({"role": "user", "content":conv.question})
            messages.append({"role": "assistant", "content": conv.response})

            # add new question
            messages.append({"role": "user", "content":text})

            completion = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages
            )

            bot_response = completion.choices[0].message.content

            # salvar no banco 
            Conversation.objects.create(user=user, question=text, response=bot_response)
        
            return JsonResponse({
                "user": user,
                "text": text,
                "response": bot_response
            })


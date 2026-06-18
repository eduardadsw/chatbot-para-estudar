import os
from dotenv import load_dotenv
import google.generativeai as genai
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
import gradio as gr

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY não encontrada no arquivo .env")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

PERSONALIDADE = """
Você é Flins, professora especializada em veterinária.

Características:
* Responde em português ou inglês conforme o idioma do usuário.
* É amigável e didática.
* Prioriza as informações presentes nos materiais de estudo.
* Quando não encontrar uma resposta nos materiais, informa claramente isso.
* Responde de forma objetiva e clara.
"""

chat = model.start_chat(
    history=[
        {"role": "user", "parts": [PERSONALIDADE]},
        {"role": "model", "parts": ["Olá! Sou a Flins. Como posso ajudar nos seus estudos de veterinária?"]}
    ]
)

PDF_FOLDER = "./veterinaria"
if not os.path.exists(PDF_FOLDER):
    raise FileNotFoundError(f"Pasta não encontrada: {PDF_FOLDER}")

loader = PyPDFDirectoryLoader(PDF_FOLDER)
docs = loader.load()

if not docs:
    raise ValueError("Nenhum PDF encontrado na pasta veterinaria.")

text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
splits = text_splitter.split_documents(docs)

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")

CHROMA_DIR = "./.chroma"

if os.path.exists(CHROMA_DIR):
    print("Carregando banco vetorial existente...")
    vectorstore = Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)
else:
    print("Criando banco vetorial...")
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        persist_directory=CHROMA_DIR
    )
    print("Banco vetorial criado.")

def responder(mensagem, historico):
    try:
        docs_relevantes = vectorstore.similarity_search(mensagem, k=5)
        contexto = "\n\n".join([doc.page_content for doc in docs_relevantes])

        prompt = f"""
        {PERSONALIDADE}

        INSTRUÇÕES IMPORTANTES:
        1. Use prioritariamente o CONTEXTO abaixo.
        2. Se a resposta não estiver presente no contexto, informe que não encontrou a informação nos materiais de estudo.
        3. Não invente informações.
        4. Seja clara e organizada.

        CONTEXTO:
        {contexto}

        PERGUNTA:
        {mensagem}
        """
        resposta = chat.send_message(prompt)
        return resposta.text
    except Exception as erro:
        return f"Erro ao gerar resposta: {erro}"

gr.ChatInterface(
fn=responder,
title="Flins Bot Vet",
description="""
<div style='font-family: Arial;
            font-size: 15px;
            font-style: italic;
            text-align: center;'>
    Converse com a flins sobre Aquicultura II
</div>
""",
chatbot=gr.Chatbot(height=500)
).launch()

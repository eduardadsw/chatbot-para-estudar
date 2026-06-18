📚 Flins Bot: Assistente Inteligente de Estudos
O Flins Bot é uma ferramenta de Inteligência Artificial baseada em RAG (Retrieval-Augmented Generation), desenvolvida para auxiliar estudantes na consulta de materiais acadêmicos. Ele utiliza o modelo Gemini para processar documentos PDF, garantindo respostas precisas, didáticas e baseadas exclusivamente no conteúdo fornecido pelo usuário.

Funcionalidades Principais
Busca Semântica (RAG): O bot não "chuta" respostas. Ele busca trechos relevantes nos PDFs carregados e usa o contexto para gerar explicações precisas.
Memória de Contexto: Interface amigável para conversação contínua.
Segurança de Dados: O sistema é configurado para priorizar o material fornecido e admitir quando não possui a informação necessária.
Modularidade: Construído com LangChain e ChromaDB para fácil manutenção e atualização do banco vetorial.

Tecnologias Utilizadas
Linguagem: Python
IA/LLM: Google Gemini (Generative AI)
Orquestração de IA: LangChain
Banco Vetorial: ChromaDB
Interface: Gradio
Processamento: pypdf (para leitura de documentos)

Como rodar localmente
python -m venv .venv
source .venv/bin/activate  # No Windows: .venv\Scripts\activate
pip install -r requirements.txt
Configure suas credenciais:
Crie um arquivo chamado .env na raiz do projeto e adicione sua chave de API do Google:
GOOGLE_API_KEY=sua_chave_aqui
Adicione seus estudos:
Coloque os arquivos PDF na pasta ./estudar e execute o programa.

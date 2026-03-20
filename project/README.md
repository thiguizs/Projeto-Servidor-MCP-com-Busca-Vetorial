# Assistente Inteligente de CRM (MCP Server)

Um servidor MCP (Model Context Protocol) desenvolvido em Python que integra banco de dados relacional com busca vetorial semântica. Este projeto atua como o "backend inteligente" para agentes de IA, permitindo o cadastro de usuários e a busca por similaridade de perfis utilizando Inteligência Artificial.

## Tecnologias Utilizadas

* **Linguagem:** Python 3.10+
* **Framework MCP:** [FastMCP](https://github.com/jlowin/fastmcp) (Exposição de Tools para IA)
* **Banco de Dados Relacional:** SQLite + SQLAlchemy (ORM)
* **Banco de Dados Vetorial:** [FAISS](https://github.com/facebookresearch/faiss) (Busca de similaridade em alta performance)
* **Embeddings AI:** `sentence-transformers` (Modelo: *all-MiniLM-L6-v2*)
* **Validação de Dados:** Pydantic

## Arquitetura do Projeto

O sistema foi desenhado separando as responsabilidades para garantir escalabilidade e fácil manutenção:

* `database.py`: Gerencia a conexão com o SQLite via SQLAlchemy, garantindo segurança contra SQL Injection e controle de sessões.
* `models.py`: Modelos Pydantic para validação estrita de dados (ex: validação de formato de E-mail).
* `embeddings.py`: Carrega o modelo de NLP na memória e transforma textos naturais em vetores matemáticos de 384 dimensões.
* `vector_store.py`: Gerencia o índice FAISS, armazenando e buscando os arrays gerados em disco.
* `server.py`: O ponto de entrada. Integra todas as peças acima e expõe as funcionalidades como Ferramentas (Tools) do protocolo MCP.

## Ferramentas (Tools) Expostas para a IA

1. `create_user(name, email, description)`: Salva o usuário no SQLite, vetoriza a descrição e guarda a representação no FAISS. Retorna o ID gerado.
2. `get_user(user_id)`: Busca os dados exatos e completos de um usuário no banco relacional a partir de seu ID.
3. `search_users(query, top_k)`: Converte a pesquisa da IA em vetor, busca os IDs mais compatíveis no FAISS e retorna os perfis completos do SQLite.

## Como Executar Localmente

**1. Instale as dependências:**
```bash
pip install -r requirements.txt

**2.execute o banco de dados:**

python setup_banco.py

**3. faça o teste**

python teste_final.py

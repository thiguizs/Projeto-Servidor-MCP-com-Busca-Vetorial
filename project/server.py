from mcp.server.fastmcp import FastMCP
from database import criaruserdb, buscar_userid
from embeddings import get_embedding
from vector_store import salvar_vector, procurar_vector

mcp = FastMCP("Assistente_CRM_Thiago")

@mcp.tool()
def create_user(name: str, email: str, description: str) -> str:
    #Cria um novo usuário no banco de dados e gera seu vetor de busca semântica.
    
    user_id = criaruserdb(name, email, description)     # Salva no SQLite e pega o ID gerado
    
    vetor = get_embedding(description)   # Gera a representação matemática (embedding) da descrição
    
    salvar_vector(user_id, vetor)   # Salva no cofre do FAISS
    
    return f"Sucesso! Usuário '{name}' criado com ID {user_id} e indexado na busca vetorial."

@mcp.tool()
def get_user(user_id: int) -> dict:
    #Busca os dados completos de um usuário através do seu ID exato.
    
    usuario = buscar_userid(user_id)
    if not usuario:
        return {"error": f"Usuário com ID {user_id} não encontrado."}
    
    return usuario

@mcp.tool()
def search_users(query: str, top_k: int = 3) -> list[dict]:
    #Faz uma busca semântica pela descrição e retorna os usuários mais compatíveis.
    
    vetor_busca = get_embedding(query)   # Transforma a pesquisa em vetor
    
    ids_encontrados = procurar_vector(vetor_busca, top_k)   # Busca os IDs mais próximos no FAISS
    
    resultados = []# Pega os dados reais desses IDs no SQLite
    for uid in ids_encontrados:
        usuario = buscar_userid(int(uid)) # Converte de numpy para int normal
        if usuario:
            resultados.append(usuario)
            
    return resultados

if __name__ == "__main__":
    print("Servidor MCP Assistente CRM pronto e rodando!")
    mcp.run()
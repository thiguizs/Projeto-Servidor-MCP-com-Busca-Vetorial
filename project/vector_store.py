import faiss
import numpy as np
import os

DIMENSION = 384 # o modelo que estou utilizando gera 384 numeros 

INDEX_ARQ = "faiss_index/crm_vectors.index" # só defini o nome do arquivo onde os vetores ficarão salvos

os.makedirs("faiss_index", exist_ok=True) # só para mandar o python criar o pasta solicitada na case

index = faiss.IndexFlatL2(DIMENSION) # isso serve para inicializar o motor de busca do faiss

vector_idmap = faiss.IndexIDMap(index)# essa comando cria um mapa que vincula o ID do usuario com o vetor do faiss

def salvar_vector(user_id: int, embedding: list[float]):
    # essa função serve para guardar um vetor de um usuario ao id dele
    
    vector_np = np.array([embedding], dtype= np.float32) # isso é so pq o faiss exige que as listas sejam convertidas para as array do numpy
    id_np = np.array([user_id], dtype=np.int64)
    
    vector_idmap.add_with_ids(vector_np, id_np) # serve para adicionar nossas arrays ao mapa de memoria
    
    faiss.write_index(vector_idmap, INDEX_ARQ) #sever para salvar no disco, ele cria o arquivo que pedi na parte de cima do codigo
    
    
def procurar_vector(query_embedding: list[float], top_k: int = 3): # esse K é so uma constante

    # essa função serve para buscar os ids dos usuarios
    
    if not os.path.exists(INDEX_ARQ):
        print("Nada econtrado, tenta de novo ai") #só tratamento de error
        return[]
    
    atual_index =  faiss.read_index(INDEX_ARQ) # isso le o cofre salvo na memoria
    
    vector_np = np.array([query_embedding], dtype=np.float32)# isso prepara a pergunta, para o estilo padrao do faiss
    
    distancia, indices = atual_index.search(vector_np, top_k) # isso retorna as distancias e os ids
    
    return [int(idx) for idx in indices[0] if idx != -1] # só filtra os id validos encontrados
    
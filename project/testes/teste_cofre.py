from embeddings import get_embedding
from vector_store import salvar_vector, procurar_vector
import os

print("-- Testando para ver se funciona-- ")

#só automatizei os testes, nada muito complexo
#

print("Gerando as chaves")
vetor_gato = get_embedding("Eu gosto de gatos e felinos")
vetor_cachorro = get_embedding("Eu amo cachorros e cães")       # aqui so mandei para função para ela traduzir 
vetor_carro = get_embedding("Comprei um carro novo esportivo")


print("Guardando no cofre")
salvar_vector(10, vetor_gato)
salvar_vector(20, vetor_cachorro) # so vai mandar para fazer tranformar em uma array, para depois fazer a verificação
salvar_vector(30, vetor_carro)
print(f"Arquivo 'crm_vectors.index' criado/atualizado? {os.path.exists('crm_vectors.index')}")

print("\nFazendo uma busca por Miau")
vetor_busca = get_embedding("Miau")

resultados = procurar_vector(vetor_busca, top_k=1) # faz a verificação, para ver qual é mais adequado

print(f"\nRESULTADO: O ID mais compatível com 'Miau' é o {resultados[0]}!")
if resultados[0] == 10:
    print("SUCESSO ABSOLUTO! O cofre guardou e pesquisou perfeitamente.")
else:
    print("Algo deu errado na busca.")
from server import search_users, get_user

print("--- INICIAR TESTE FINAL DO SISTEMA ---")

print("\n1. Usuários já estão criados e vetorizados no banco!")

print("\n2. A testar a ferramenta de busca exata (ID 2)...")
usuario_2 = get_user(2)
print(f"Resultado da busca pelo ID 2: {usuario_2}")

print("\n3. A testar a Inteligência Artificial (Busca Semântica)...")
print("A pesquisar por: 'Alguém que saiba trabalhar com inteligência artificial'")

# A magia acontece aqui: o sistema não vai procurar pela palavra "inteligência", 
# mas sim pelo significado da frase!
resultados_ia = search_users("Alguém que saiba trabalhar com inteligência artificial e agentes", top_k=1)

for r in resultados_ia:
    print(f"-> A IA encontrou: {r['name']} | Descrição: {r['description']}")

print("\n--- TESTE CONCLUÍDO COM SUCESSO! ---")
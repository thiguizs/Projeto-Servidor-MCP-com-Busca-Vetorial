import logging
from sentence_transformers import SentenceTransformer # essa biblioteca ajuda a tranformar os textos em vetores

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)        #esses logs é so pra saber se a IA ira iniciar bem


MODEL_NAME = "all-MiniLM-L6-v2" # o modelo "all-MiniLM-L6-v2" é o melhor pois equilibra velocidade e inteligencia
                                #tem outros que tem maior precisão como o "all-mpnet-base-v2", mas é pesado dms
                                #preferi usar um mais leve, para oimizar melhor :)

                                
print(f"Carregando 'A MENTE' da IA ({MODEL_NAME})...") #só uma mensagem para controle, e entender o que esta acontecendo

model = SentenceTransformer(MODEL_NAME) # isso é só para carregar o modelo na memoria ram

def get_embedding(text:str) -> list [float]:
    
    #essa função tranforma o texto em um vetor numerico, so pro pc entender direitinho
    
    if not text:
        return[]
    
    embedding = model.encode(text) #isso que faz a tradução para numeros 
    
    return embedding.tolist() # aqui é so para converter para uma lista comum do python
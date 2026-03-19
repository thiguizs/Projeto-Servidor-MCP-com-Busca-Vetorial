from pydantic import BaseModel, EmailStr 
#importei da biblioteca pydantic o EmailStr(prefiro fazer isso do que escrever uma regex completa )

class usercriar(BaseModel):
    name: str
    email: EmailStr     #esquema Mais Ou Menos Simples Para Validação De Dados De Criação Do Usuario
    description: str

 
class userreposta(BaseModel):
    id:str # vai ser nossa primary key(para filtragem)
    name: str
    email: EmailStr     #esquema para validar a reposta e enviarmos novamente
    description: str

class UserSearchResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    description: str
    score: float # O FAISS vai nos dar essa pontuação
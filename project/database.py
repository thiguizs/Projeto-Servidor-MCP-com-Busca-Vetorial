import logging
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker


logging.basicConfig(level=logging.INFO) #preferir usar esses logs do que os prints para não ocorrer uma perda de dados importantes
logger = logging.getLogger(__name__)

SQLALCHEMY_DATABASE_URL = "sqlite:///./BD_user.db" # aqui é onde sera salvo localmente

engine = create_engine(  #engine vai servir para "traduzir" o codigo
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
                                            #esse comando é essencial para servidores MCP, ele ajuda a varias requisições chegarem ao mesmo tempo
)

SessionLocal= sessionmaker(autocommit=False, autoflush=False, bind=engine) # isso vai servir só pra ter um controle, para abrir e fecar sessões para cada usuario

Base = declarative_base()

class DBuser(Base):
    #Modelo ORM, vai me ajudar a mapear como a tabela "user" sera criada dentro do banco de dados
    
    __tablename__ = "user"
    
    id = Column(Integer, primary_key=True, index=True)
    #a primary key sera para que cada usuario tenha um id unico
    #o index é so para fazer uma busca por id de forma mais rapida
    
    name = Column(String, index=True)
    
    email = Column(String, unique=True, index=True)
    #o unique serve para impedir que dois ou mais usuarios tenho o mesmo email
    
    description=Column(String)
    
def init_db():
    
    Base.metadata.create_all(bind=engine)
    logging.info("Banco de dados de Thiago(eu mesmo:)) iniciado")
    

def criaruserdb(name:str, email:str, description:str) -> int:
    #funçao pra salvar o usuario no banco de dados e retornar o id gerado
    
    db = SessionLocal() # iniciar o banco de dados
    try:
        novo_user = DBuser(name=name, email=email, description=description)
        db.add(novo_user)# serve para adicionar um novo usuario
        db.commit() # salvar esse novo usuario
        db.refresh(novo_user) # serve para atualizar
        return novo_user.id
        
    except Exception as e:
            db.rollback()
            logger.error(f"error ao salvar o usuario{e}") #tratamento de error
            raise e
    
    finally:
        db.close() # fechar o banco de dados
        
def buscar_userid(user_id:int) -> dict:
    # essa função server para buscar o id de usuario e retornar um dicionario
    
    db = SessionLocal() # iniciar o banco de dados
    try:
        usuario = db.query(DBuser).filter(DBuser.id == user_id).first() # aqui funciona igual o select, basicamente se fosse com sql
                                                                        # seria assim "SELECT * FROM user WHERE id = user_id LIMIT 1;"

        if usuario: # usuario retornar true
            return{
                "id": usuario.id,
                "name": usuario.name,   #caso ache, retorne essas informações
                "email": usuario.email,
                "description": usuario.description
            }
        return None
    
    finally:
        db.close() #fechar o banco de dados
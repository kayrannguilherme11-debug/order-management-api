from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy_utils.types import ChoiceType


# cria a conexão do seu banco
db = create_engine("sqlite:///banco.db")

# cria a base do banco de dados
base = declarative_base()

# criar as classes/tabelas do banco

class Usuario(base):
    __tablename__="usuarios"

    id = Column("id", Integer, primary_key=True, autoincrement=True) #autoincrement significa que quando criar um novo id não vou precisar dizer seu novo id, isso é feito automaticamente!
    nome = Column("nome", String)
    email = Column("email", String, nullable=False)
    senha = Column("senha", String)
    ativo = Column("ativo", Boolean)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin


# Pedido
class Pedido(base):
    __tablename__ = "pedidos"

    #STATUS_PEDIDOS = (
     #   ("PENDENTE", "PENDENTE"),
      #  ("CANCELADO", "CANCELADO"),
       # ("FINALIZADO", "FINALIZADO")
    #)

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String ) 
    usuario =  Column(Integer, ForeignKey("usuarios.id"))
    preco = Column("preco", Float)
    itens =  relationship("ItemPedido", cascade="all, delete")

    def to_dict(self):
         return{
              "id": self.id,
              "usuario": self.usuario,
              "status": self.status,
              "preco": self.preco
         }

    def calcular_preco(self):
            # pecorrer todos os itens do pedido
             # somar todos os preços de todos os itens dos pedidos
            # editar no campo "preço" o valor final do preço do pedido
            self.preco = sum(item.preco_unitario * item.quantidade for item in self.itens)

# IntensPedido
class ItemPedido(base):
    __tablename__ = "Itens_pedido"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    quantidade = Column ("quantidade", Integer)
    sabor = Column("sabor", String)
    tamanho = Column("tamanho", String)
    preco_unitario = Column("preco_unitario", Float)
    pedido = Column("pedido", ForeignKey("pedidos.id"))

    def __init__(self, quantidade, sabor, tamanho, preco_unitario, pedido):
        self.quantidade = quantidade
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco_unitario = preco_unitario
        self.pedido = pedido
   
# migrar o banco de daodos

# criar a migração: alembic revision --autogenerate -m "Alterar repr pedidos"
# executar a migração: alembic upgrade head
    

# executa a criação dos metadados do seu banco (cria efetivamente o banco de dados)
 


from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from dependecies import pegar_sessao, verificar_token
from schemas import PedidoSchema, ItemPedidoSchema, ResponsePedidoSchema
from models import Pedido, Usuario, ItemPedido
from typing import List


order_router = APIRouter(prefix="/pedidos", tags=["pedidos"], dependencies=[Depends(verificar_token)])

@order_router.get("/")
async def pedidos():
    """
      Essa é a rota padrão de pedidos do nosso sistema. Todas as rotas precisam de autenticação
    """
    return {"mensagem": "você acessou a rota de pedidos"}
@order_router.post("/pedido")
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario=pedido_schema.usuario)
    session.add(novo_pedido)
    session.commit()
    return{"mensagem": f"Pedido criado com sucesso. ID do pedido:, {novo_pedido.id}"}

@order_router.post("/pedido/cancelar/{id_pedido}")
async def cancelar_pedido(id_pedido: int, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    # usuáro.admin = true
    # usuário.id = pedido_usuário
    pedido = session.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail="Você não tem autorização para fazer essa modificação")
    pedido.status = "CANCELADO"
    session.commit()
    return {
        "mensagem": f"Pedido número: {id_pedido} cancelado com sucesso", 
        "pedido": pedido.to_dict()
    } 

@order_router.get("/listar")
async def listar_pedidos( session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    if not usuario.admin:
        raise HTTPException(status_code=401, detail="Você não tem autorização para essa função")
    else:
      pedidos = session.query(Pedido).all()
    return{
            "pedidos": [p.to_dict() for p in pedidos]
          }

@order_router.post("/pedido/remover-Item/{id_item_pedido}")
async def remover_item_pedido(id_Item_pedido: int, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    item_pedido = session.query(ItemPedido).filter(ItemPedido.id==id_Item_pedido).first()
    if not item_pedido:                                                          
        raise HTTPException(status_code=400, detail="Item no Pedido não existente")
    pedido = session.query(Pedido).filter(Pedido.id==item_pedido.pedido).first() 
    if not usuario.admin and usuario.id != pedido.usuario:                       
        raise HTTPException(status_code=401, detail="Você não tem autorização")
    session.delete(item_pedido)
    pedido.calcular_preco()                                                      
    session.commit()
    return {
        "Mensagem": "Item removido com sucesso",
        "quantidade_item_pedido": len (pedido.item),                                            
        "Pedido": pedido.to_dict()                                                         
    }
#FInalizar pedido
@order_router.post("/pedido/finalizar/{id_pedido}")
async def finalizar_pedido(id_pedido: int, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    pedido = session.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail="Você não tem autorização para fazer essa modificação")
    pedido.status = "FINALIZADO"
    session.commit()
    return {
        "mensagem": f"Pedido número: {pedido.id} finalizado com sucesso", 
        "pedido": pedido.to_dict()
    } 

#Vizualizar 1 pedido
@order_router.get("/pedido/id_pedido")
async def vizualizar_pedido(id_pedido: int, session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    pedido = session.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail="Você não tem autorização para fazer essa modificação")
    return {
       "quantidade_itens_pedido": len(pedido.itens),
       "pedido": pedido.to_dict()
    }

#Vizualizar todos os pedidos de 1 usuario
@order_router.get("/listar/pedidos-usuario", response_model=List[ResponsePedidoSchema])
async def listar_pedidos( session: Session = Depends(pegar_sessao), usuario: Usuario = Depends(verificar_token)):
    pedidos = session.query(Pedido).filter(Pedido.usuario==usuario.id).all()
    return pedidos

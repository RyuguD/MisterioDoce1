import os
from flask import Blueprint, request, session, redirect, url_for, render_template, flash
from services.db_utils import execute_query # Modificado para usar execute_query

cart_bp = Blueprint("cart", __name__)

@cart_bp.route("/")
def ver_carrinho():
    carrinho = session.get("carrinho", [])
    for item in carrinho:
        item["preco_unitario"] = float(item.get("preco_unitario", 0))
        item["quantidade"] = int(item.get("quantidade", 1))
        item["valor"] = item["preco_unitario"] * item["quantidade"]
    total = sum(item["valor"] for item in carrinho)
    total_formatado = f"{total:.2f}"
    return render_template("carrinho.html", carrinho=carrinho, total=total_formatado)

@cart_bp.route("/adicionar_ao_carrinho", methods=["POST"])
def adicionar_ao_carrinho():
    idprodutos = request.form["item_id"]
    nome_produto = request.form["nome_produto"]
    preco_unitario = float(request.form["valor"])

    query = "SELECT imagem_produto FROM produtos WHERE idprodutos = ?"
    params = (idprodutos,)
    # Usar fetch_one=True pois esperamos apenas um resultado ou nenhum
    produto_result = execute_query(query, params, fetch_one=True) 

    imagem_rel_path = "default_image.png" # Default image
    if produto_result and produto_result["imagem_produto"]:
        imagem_rel_path = produto_result["imagem_produto"]
    
    # O caminho da imagem já deve estar relativo ao diretório static/uploads/
    # Se não estiver, e for um caminho absoluto, precisaria ser ajustado aqui.
    # Por ora, assumimos que o BD armazena o caminho relativo correto.
    # imagem_produto_nome = os.path.basename(imagem_rel_path) # Apenas se imagem_rel_path fosse absoluto

    if "carrinho" not in session:
        session["carrinho"] = []
    carrinho = session["carrinho"]

    item_existente = next((item for item in carrinho if item["idprodutos"] == idprodutos), None)

    if item_existente:
        item_existente["quantidade"] += 1
        item_existente["valor"] = item_existente["preco_unitario"] * item_existente["quantidade"]
        flash(f"{nome_produto} já estava no carrinho. A quantidade foi aumentada!", "success")
    else:
        carrinho.append({
            "idprodutos": idprodutos,
            "nome_produto": nome_produto,
            "preco_unitario": preco_unitario,
            "quantidade": 1,
            "valor": preco_unitario,
            "imagem_produto": imagem_rel_path # Usar o caminho relativo da imagem
        })
        flash(f"{nome_produto} foi adicionado ao carrinho!", "success")
    
    session.modified = True
    return redirect(url_for("public.index"))

@cart_bp.route("/aumentar_quantidade", methods=["POST"])
def aumentar_quantidade():
    item_id = request.form["item_id"]
    nome_produto = request.form["nome_produto"]
    carrinho = session.get("carrinho", [])
    for item in carrinho:
        if item["idprodutos"] == item_id:
            if "quantidade" not in item:
                item["quantidade"] = 1
            item["quantidade"] += 1
            item["valor"] = item["preco_unitario"] * item["quantidade"]
            session.modified = True
            flash(f"A quantidade de {nome_produto} foi aumentada!", "success")
            break
    return redirect(url_for("cart.ver_carrinho"))

@cart_bp.route("/diminuir_quantidade", methods=["POST"])
def diminuir_quantidade():
    item_id = request.form["item_id"]
    nome_produto = request.form["nome_produto"]
    if "carrinho" not in session:
        flash("Seu carrinho está vazio!", "warning")
        return redirect(url_for("public.index"))
    carrinho = session["carrinho"]
    for item in carrinho:
        if item["idprodutos"] == item_id:
            if item["quantidade"] > 1:
                item["quantidade"] -= 1
                item["valor"] = item["preco_unitario"] * item["quantidade"]
                session.modified = True
                flash(f"A quantidade de {nome_produto} foi diminuída!", "success")
            else:
                flash(f"A quantidade de {nome_produto} não pode ser diminuída além de 1!", "warning")
            return redirect(url_for("cart.ver_carrinho"))
    flash(f"O item {nome_produto} não foi encontrado no carrinho!", "danger")
    return redirect(url_for("cart.ver_carrinho"))

@cart_bp.route("/remover_item", methods=["POST"])
def remover_item():
    item_id = request.form["item_id"]
    carrinho = session.get("carrinho", [])
    item_removido_nome = None
    # Encontra o nome do item antes de remover para a mensagem flash
    for item in carrinho:
        if item["idprodutos"] == item_id:
            item_removido_nome = item["nome_produto"]
            break
    
    carrinho_atualizado = [item for item in carrinho if item["idprodutos"] != item_id]
    
    if len(carrinho_atualizado) < len(carrinho): # Verifica se algum item foi realmente removido
        session["carrinho"] = carrinho_atualizado
        session.modified = True
        if item_removido_nome:
             flash(f"O item \"{item_removido_nome}\" foi removido com sucesso do seu carrinho.", "success")
        else: # Caso não encontre o nome, mas removeu (improvável se a lógica estiver correta)
             flash("Um item foi removido com sucesso do seu carrinho.", "success")
    else:
        flash("O item não foi encontrado no carrinho.", "danger")

    return redirect(url_for("cart.ver_carrinho"))

def calcular_total_carrinho(carrinho):
    return sum(float(item["preco_unitario"]) * int(item["quantidade"]) for item in carrinho)


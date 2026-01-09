import os
from flask import Blueprint, render_template, request, redirect, flash, url_for
from werkzeug.utils import secure_filename
from services.db_utils import execute_query # Modificado para usar execute_query

admin_bp = Blueprint("admin", __name__)

# Definir o diretório de uploads e as extensões permitidas
UPLOAD_FOLDER = "static/uploads/"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

# Função para verificar se o arquivo é válido
def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@admin_bp.route("/")
def admin():
    produtos = execute_query("SELECT * FROM produtos")
    return render_template("admin.html", produtos=produtos)


@admin_bp.route("/add", methods=["POST"])
def add_item():
    nome_produto = request.form["nome_produto"]
    valor = float(request.form["valor"])
    
    imagem_produto_path = None # Caminho relativo para salvar no BD
    if "imagem_produto" in request.files:
        imagem = request.files["imagem_produto"]
        if imagem and allowed_file(imagem.filename):
            filename = secure_filename(imagem.filename)
            # Salvar a imagem em um local absoluto
            save_path = os.path.join(os.getcwd(), "MisterioDoce", UPLOAD_FOLDER, filename) # Ajuste para caminho absoluto
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            imagem.save(save_path)
            imagem_produto_path = os.path.join(UPLOAD_FOLDER, filename) # Salvar caminho relativo no BD
            print(f"Imagem salva em: {save_path}")
            print(f"Caminho no BD: {imagem_produto_path}")
        else:
            print("Nenhuma imagem válida enviada ou formato inválido.")
    
    query = "INSERT INTO produtos (nome_produto, valor, imagem_produto) VALUES (?, ?, ?)"
    params = (nome_produto, valor, imagem_produto_path)
    execute_query(query, params)
    
    flash(f"O produto \"{nome_produto}\" adicionado com sucesso!", "success")
    return redirect(url_for("admin.admin")) # Corrigido para admin.admin


@admin_bp.route("/update", methods=["POST"])
def update_item():
    item_id = request.form["item_id"]
    nome_produto = request.form["novo_nome"]
    valor = float(request.form["novo_valor"])
    
    imagem_produto_path = None
    if "imagem_produto" in request.files:
        imagem = request.files["imagem_produto"]
        if imagem and allowed_file(imagem.filename):
            filename = secure_filename(imagem.filename)
            save_path = os.path.join(os.getcwd(), "MisterioDoce", UPLOAD_FOLDER, filename) # Ajuste para caminho absoluto
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            imagem.save(save_path)
            imagem_produto_path = os.path.join(UPLOAD_FOLDER, filename) # Salvar caminho relativo no BD
            print(f"Nova imagem salva em: {save_path}")
            print(f"Caminho no BD: {imagem_produto_path}")
        else:
            print("Formato de imagem inválido ou nenhum arquivo enviado.")

    if imagem_produto_path:
        query = "UPDATE produtos SET nome_produto=?, valor=?, imagem_produto=? WHERE idprodutos=?"
        params = (nome_produto, valor, imagem_produto_path, item_id)
    else:
        query = "UPDATE produtos SET nome_produto=?, valor=? WHERE idprodutos=?"
        params = (nome_produto, valor, item_id)

    execute_query(query, params)

    flash(f"O produto \"{nome_produto}\" foi atualizado com sucesso!", "success")
    return redirect(url_for("admin.admin")) # Corrigido para admin.admin


@admin_bp.route("/delete", methods=["POST"])
def delete_item():
    item_id = request.form["item_id"]
    query = "DELETE FROM produtos WHERE idprodutos = ?"
    params = (item_id,)
    execute_query(query, params)
    
    flash("O produto foi deletado com sucesso!", "danger")
    return redirect(url_for("admin.admin")) # Corrigido para admin.admin


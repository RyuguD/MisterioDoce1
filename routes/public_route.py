# public_routes.py
from flask import Blueprint, render_template, request, session, redirect, flash, url_for
from services.db_utils import execute_query # Modificado para usar execute_query
from routes.cart_route import calcular_total_carrinho

public_bp = Blueprint("public", __name__)

@public_bp.route("/")
def index():
    # A query SQL para SQLite não precisa de `dictionary=True` na conexão,
    # pois `conn.row_factory = sqlite3.Row` já foi definido em db_utils.py
    itens = execute_query("SELECT idprodutos, nome_produto, valor, imagem_produto FROM produtos")
    
    # Opcional: Verificar se os caminhos das imagens estão corretos para exibição no template
    # Se o UPLOAD_FOLDER não estiver incluído no caminho da imagem no BD, pode ser necessário prefixá-lo aqui
    # Exemplo: item['imagem_produto'] = url_for('static', filename=item['imagem_produto'])
    # No entanto, como o admin_route salva com UPLOAD_FOLDER, deve estar correto.

    return render_template("index.html", itens=itens)


@public_bp.route("/pagamento", methods=["GET", "POST"])
def pagamento():
    carrinho = session.get("carrinho", [])
    if not carrinho:
        flash("Seu carrinho está vazio!", "warning")
        return redirect(url_for("public.index"))

    total = calcular_total_carrinho(carrinho)

    if request.method == "POST":
        # Esta parte parece ser para um fluxo de pagamento manual/simulado
        # Não há interações com banco de dados aqui, apenas com a sessão e formulário
        valor_pagamento = float(request.form.get("valor_pagamento", 0))
        if abs(valor_pagamento - total) > 0.01: # Comparação de float com tolerância
            flash("O valor do pagamento não corresponde ao total do carrinho.", "danger")
            return redirect(url_for("public.pagamento"))
        
        # Limpar carrinho após o "pagamento" bem-sucedido
        # session.pop('carrinho', None)
        # flash("Pagamento processado com sucesso!", "success")
        # return redirect(url_for('public.index')) 
        # O template pagamento.html parece ser o destino final, ou uma página de confirmação.
        # O código original renderiza pagamento.html com valor_pagamento.
        # Se for uma simulação, pode ir para uma página de compra certa.
        # Por ora, manteremos o comportamento original de renderizar pagamento.html
        return render_template("pagamento.html", valor_pagamento=valor_pagamento, total_carrinho=total, carrinho=carrinho)

    return render_template("pagamento.html", valor_pagamento=total, total_carrinho=total, carrinho=carrinho)


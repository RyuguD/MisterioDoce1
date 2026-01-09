from flask import Blueprint, request, jsonify
import qrcode
from io import BytesIO
from routes.cart_route import calcular_total_carrinho 

# Configuração do Blueprint
payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/start-payment', methods=['POST'])
def start_payment():
    try:
        data = request.json
        carrinho = data.get('carrinho')  # Lista de itens no carrinho
        customer_info = data.get('customer_info')  # Dados do cliente

        if not carrinho or not customer_info:
            return jsonify({'error': 'Faltam informações para processar o pagamento'}), 400

        # Calcula o valor total do carrinho usando a função importada
        total = calcular_total_carrinho(carrinho)

        # Gera uma string de pagamento (ex.: PIX ou instruções)
        payment_instructions = f"Pagamento para Loja X\nValor: R$ {total:.2f}\nChave PIX: sua_chave_pix"

        # Gera o QR Code
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(payment_instructions)
        qr.make(fit=True)

        # Salva o QR Code em um buffer
        img = qr.make_image(fill='black', back_color='white')
        buffer = BytesIO()
        img.save(buffer, format="PNG")
        buffer.seek(0)

        return jsonify({
            'message': 'Pagamento iniciado',
            'total': f"R$ {total:.2f}",
            'instructions': payment_instructions
        }), 201

    except Exception as e:
        return jsonify({'error': 'Erro interno no servidor', 'details': str(e)}), 500

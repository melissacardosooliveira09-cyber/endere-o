from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Rota inicial
@app.route('/')
def inicio():
    return render_template('index.html')


# Rota para buscar o CEP
@app.route('/buscarcep', methods=['POST'])
def buscarcep():

    cep = request.form.get('cep')

    url_api = 'https://viacep.com.br/ws/' + cep + '/json/'

    response = requests.get(url_api)
    dados = response.json()

    if 'erro' in dados:
        return render_template('index.html', erro="CEP não encontrado!")

    return render_template(
        'index.html',
        endereco=dados
    )


if __name__ == '__main__':
    app.run(debug=True)
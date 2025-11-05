from flask import Flask, render_template, request
from time import time

app = Flask(__name__)

@app.route('/')
def formulario():
    return render_template('index.html')

@app.route('/verificar', methods=['POST'])
def verificar_idade():
    try:
        idade = int(request.form['idade'])

        if idade < 16:
            resultado = f"Com {idade} anos, Você não pode votar."
        elif 16 <= idade < 18 or idade > 70:
            resultado = f"Com {idade} anos, o voto é opcional."
        else:
            resultado = f"Com {idade} anos, o voto é obrigatório."
    except ValueError:
        resultado = "Erro: por favor, insira uma idade válida."

    return render_template('index.html', resultado_final=resultado)

if __name__ == '__main__':
    app.run(debug=True)

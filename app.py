from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista para armazenar os cadastros
cadastros = []

# Cursos disponíveis
NOMES_CURSOS = {
    "web": "Programação Web",
    "ia": "Inteligência Artificial",
    "design": "Design"
}


# Página inicial
@app.route("/")
def inicio():
    return redirect(url_for("cadastro"))


# Página de cadastro
@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():

    erro = None

    if request.method == "POST":

        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip()
        idade_str = request.form.get("idade", "").strip()
        curso_codigo = request.form.get("curso", "")

        # Verificar campos obrigatórios
        if not nome or not email or not idade_str or curso_codigo not in NOMES_CURSOS:

            erro = "Preencha todos os campos corretamente."

        else:

            # Verificar se a idade é um número
            try:
                idade = int(idade_str)

                if idade < 14 or idade > 99:

                    erro = "A idade deve estar entre 14 e 99 anos."

                else:

                    # Salvar cadastro na lista
                    cadastros.append({
                        "nome": nome,
                        "email": email,
                        "idade": idade,
                        "cursos": NOMES_CURSOS[curso_codigo]
                    })

                    return redirect(url_for("cadastro"))

            except ValueError:

                erro = "Digite uma idade válida."

    # Exibir página de cadastro
    return render_template(
        "cadastro.html",
        erro=erro,
        cadastros=cadastros,
        cursos=NOMES_CURSOS
    )


# Executar aplicação
if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for, g
import sqlite3

app = Flask(__name__)

DATABASE = "database.db"

def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()

@app.cli.command("init-db")
def init_db_command():
    """Cria as tabelas do banco de dados."""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL)
    """)
    conn.commit()
    conn.close()
    print("Banco de dados inicializado.")

def inserirUsuario(nome):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
            INSERT INTO usuarios (nome)
            VALUES (?)
        """, (nome, ))
    conn.commit()

def listarUsuarios():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    return usuarios

def obterUsuario(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id, ))
    usuario = cursor.fetchone()
    return usuario

def atualizarUsuario(id, nome):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET nome = ? WHERE id = ?", (nome, id))
    conn.commit()

def removerUsuario(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id = ?", (id, ))
    conn.commit()    

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nome = request.form.get("nome")
        if nome:
            inserirUsuario(nome.capitalize())
        return redirect(url_for("index"))
    usuarios = listarUsuarios()
    return render_template("index.html", usuarios=usuarios)

@app.route("/edit/<int:id>")
def edit(id):
    usuario = obterUsuario(id)
    if usuario:
        return render_template("edit.html", usuario=usuario)
    return redirect(url_for("index"))

@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    nome = request.form.get("nome")
    if nome:
        atualizarUsuario(id, nome.capitalize())
    return redirect(url_for("index"))

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    removerUsuario(id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug = True)
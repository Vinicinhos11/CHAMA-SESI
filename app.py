from flask import Flask, render_template, request, redirect, url_for, session, flash, send_from_directory
import sqlite3
import os
import unicodedata

from werkzeug.utils import secure_filename
from uuid import uuid4

app = Flask(__name__)

app.secret_key = "chama-sesi-chave-secreta"


# CONFIGURAÇÕES DE UPLOAD

UPLOAD_FOLDER = os.path.join(app.root_path, "uploads")

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

EXTENSOES_PERMITIDAS = {"jpg", "jpeg", "png", "webp"}


# CONEXAO COM O BANCO

def conectar_banco():
    caminho_banco = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "chama_sesi.db"
    )

    print("BANCO USADO PELO FLASK:")
    print(caminho_banco)

    conexao = sqlite3.connect(caminho_banco)
    conexao.row_factory = sqlite3.Row

    return conexao


# PERMISSOES POR CARGO

def normalizar_cargo(cargo):
    cargo = cargo.strip().lower()
    cargo = unicodedata.normalize("NFD", cargo)

    cargo = "".join(
        caractere
        for caractere in cargo
        if unicodedata.category(caractere) != "Mn"
    )

    return cargo


def eh_tecnico():
    cargo = normalizar_cargo(
        session.get("usuario_cargo", "")
    )

    return cargo in [
        "tecnico",
        "funcionario",
        "admin",
        "administrador"
    ]


def eh_admin():
    cargo = normalizar_cargo(
        session.get("usuario_cargo", "")
    )

    return cargo in ["admin", "administrador"]


# LOGIN

@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        senha = request.form["senha"]

        conexao = conectar_banco()

        usuario = conexao.execute(
            """
            SELECT *
            FROM usuarios
            WHERE email = ?
            AND senha = ?
            AND ativo = 1
            """,
            (email, senha)
        ).fetchone()

        conexao.close()

        if usuario:

            session["usuario_id"] = usuario["id"]
            session["usuario_nome"] = usuario["nome"]
            session["usuario_cargo"] = usuario["cargo"]

            return redirect(url_for("inicio"))

        else:

            return render_template(
                "login.html",
                erro="E-mail ou senha incorretos."
            )

    return render_template("login.html")


# DASHBOARD

@app.route("/inicio")
def inicio():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar_banco()

    usuario_id = session["usuario_id"]

    meus_chamados = conexao.execute(
        """
        SELECT COUNT(*) AS total
        FROM chamados
        WHERE usuario_id = ?
        """,
        (usuario_id,)
    ).fetchone()["total"]

    total_escola = conexao.execute(
        """
        SELECT COUNT(*) AS total
        FROM chamados
        """
    ).fetchone()["total"]

    em_aberto = conexao.execute(
        """
        SELECT COUNT(*) AS total
        FROM chamados
        INNER JOIN status_chamados
            ON chamados.status_id = status_chamados.id
        WHERE status_chamados.nome = 'Aberto'
        """
    ).fetchone()["total"]

    resolvidos = conexao.execute(
        """
        SELECT COUNT(*) AS total
        FROM chamados
        INNER JOIN status_chamados
            ON chamados.status_id = status_chamados.id
        WHERE status_chamados.nome = 'Resolvido'
        """
    ).fetchone()["total"]

    chamados_recentes = conexao.execute(
        """
        SELECT
            chamados.id,
            chamados.titulo,
            categorias.nome AS categoria,
            status_chamados.nome AS status,
            chamados.data_abertura
        FROM chamados
        INNER JOIN categorias
            ON chamados.categoria_id = categorias.id
        INNER JOIN status_chamados
            ON chamados.status_id = status_chamados.id
        ORDER BY chamados.data_abertura DESC
        LIMIT 5
        """
    ).fetchall()

    dados_status = conexao.execute(
        """
        SELECT
            status_chamados.nome AS status,
            COUNT(chamados.id) AS total
        FROM status_chamados
        LEFT JOIN chamados
            ON chamados.status_id = status_chamados.id
        GROUP BY status_chamados.id
        ORDER BY status_chamados.id
        """
    ).fetchall()

    conexao.close()

    return render_template(
        "inicio.html",
        nome=session["usuario_nome"],
        cargo=session["usuario_cargo"],
        eh_tecnico=eh_tecnico(),
        eh_admin=eh_admin(),
        meus_chamados=meus_chamados,
        total_escola=total_escola,
        em_aberto=em_aberto,
        resolvidos=resolvidos,
        chamados_recentes=chamados_recentes,
        dados_status=dados_status
    )


# CADASTRO

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():

    if request.method == "POST":

        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]

        conexao = conectar_banco()

        try:

            conexao.execute(
                """
                INSERT INTO usuarios
                (nome, email, senha, cargo, setor, ativo)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (nome, email, senha, "Usuário", None, 1)
            )

            conexao.commit()
            conexao.close()

            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            conexao.close()

            return render_template(
                "cadastro.html",
                erro="Este e-mail já está cadastrado."
            )

    return render_template("cadastro.html")


# MEUS CHAMADOS

@app.route("/meus-chamados")
def meus_chamados():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar_banco()

    chamados = conexao.execute(
        """
        SELECT
            chamados.id,
            chamados.titulo,
            chamados.descricao,
            chamados.prioridade,
            chamados.data_abertura,
            categorias.nome AS categoria,
            status_chamados.nome AS status
        FROM chamados
        INNER JOIN categorias
            ON chamados.categoria_id = categorias.id
        INNER JOIN status_chamados
            ON chamados.status_id = status_chamados.id
        WHERE chamados.usuario_id = ?
        ORDER BY chamados.data_abertura DESC
        """,
        (session["usuario_id"],)
    ).fetchall()

    conexao.close()

    return render_template(
        "meus_chamados.html",
        chamados=chamados,
        cargo=session["usuario_cargo"],
        eh_tecnico=eh_tecnico(),
        eh_admin=eh_admin()
    )


# CHAMADOS DA ESCOLA

@app.route("/chamados")
def chamados():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    if not eh_tecnico():
        return redirect(url_for("meus_chamados"))

    conexao = conectar_banco()

    chamados = conexao.execute(
        """
        SELECT
            chamados.id,
            chamados.titulo,
            chamados.prioridade,
            chamados.data_abertura,
            categorias.nome AS categoria,
            status_chamados.nome AS status,
            usuarios.nome AS solicitante
        FROM chamados
        INNER JOIN categorias
            ON chamados.categoria_id = categorias.id
        INNER JOIN status_chamados
            ON chamados.status_id = status_chamados.id
        INNER JOIN usuarios
            ON chamados.usuario_id = usuarios.id
        ORDER BY chamados.data_abertura DESC
        """
    ).fetchall()

    conexao.close()

    return render_template(
        "chamados.html",
        chamados=chamados,
        cargo=session["usuario_cargo"],
        eh_tecnico=eh_tecnico(),
        eh_admin=eh_admin()
    )



# CRIAR CHAMADO

@app.route("/criar-chamado", methods=["GET", "POST"])
def criar_chamado():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    cargo_atual = normalizar_cargo(
    session.get("usuario_cargo", "")
)

    if cargo_atual in ["tecnico", "funcionario"]:
        return redirect(url_for("meus_chamados"))

    conexao = conectar_banco()

    categorias_padrao = [
        ("Informática", "Problemas relacionados a computadores e sistemas."),
        ("Internet", "Problemas relacionados à internet e rede."),
        ("Equipamentos", "Problemas com equipamentos da escola."),
        ("Estrutura", "Problemas relacionados à estrutura da escola."),
        ("Outros", "Outros tipos de problemas.")
    ]

    for nome, descricao in categorias_padrao:
        conexao.execute(
            """
            INSERT OR IGNORE INTO categorias
            (nome, descricao)
            VALUES (?, ?)
            """,
            (nome, descricao)
        )

    conexao.execute(
        """
        INSERT OR IGNORE INTO status_chamados
        (nome)
        VALUES (?)
        """,
        ("Aberto",)
    )

    conexao.commit()

    if request.method == "POST":

        titulo = request.form["titulo"]
        categoria_id = request.form["categoria_id"]
        local = request.form["local"]
        prioridade = request.form["prioridade"]
        descricao = request.form["descricao"]

        arquivo = request.files.get("anexo")

        nome_arquivo = None
        caminho_arquivo = None

        # Verifica se foi enviada uma imagem
        if arquivo and arquivo.filename:

            nome_original = secure_filename(arquivo.filename)

            if "." not in nome_original:
                conexao.close()
                flash("Arquivo inválido.")
                return redirect(url_for("criar_chamado"))

            extensao = nome_original.rsplit(".", 1)[1].lower()

            if extensao not in EXTENSOES_PERMITIDAS:
                conexao.close()
                flash("Formato inválido. Envie JPG, JPEG, PNG ou WEBP.")
                return redirect(url_for("criar_chamado"))

            nome_arquivo = f"{uuid4().hex}.{extensao}"

            os.makedirs(UPLOAD_FOLDER, exist_ok=True)

            caminho_completo = os.path.join(
                UPLOAD_FOLDER,
                nome_arquivo
            )

            caminho_arquivo = f"uploads/{nome_arquivo}"

        descricao_completa = f"Local: {local}\n\n{descricao}"

        status = conexao.execute(
            """
            SELECT id
            FROM status_chamados
            WHERE nome = ?
            """,
            ("Aberto",)
        ).fetchone()

        try:

            cursor = conexao.execute(
                """
                INSERT INTO chamados
                (
                    titulo,
                    descricao,
                    prioridade,
                    status_id,
                    usuario_id,
                    categoria_id,
                    tecnico_id
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    titulo,
                    descricao_completa,
                    prioridade,
                    status["id"],
                    session["usuario_id"],
                    categoria_id,
                    None
                )
            )

            chamado_id = cursor.lastrowid

            # Salva a imagem e registra no banco
            if nome_arquivo:

                arquivo.save(caminho_completo)

                conexao.execute(
                    """
                    INSERT INTO anexos
                    (
                        chamado_id,
                        nome_arquivo,
                        caminho_arquivo
                    )
                    VALUES (?, ?, ?)
                    """,
                    (
                        chamado_id,
                        nome_arquivo,
                        caminho_arquivo
                    )
                )

            conexao.commit()

            conexao.close()

            return redirect(url_for("meus_chamados"))

        except Exception:

            conexao.rollback()

            if nome_arquivo and os.path.exists(caminho_completo):
                os.remove(caminho_completo)

            conexao.close()

            flash("Não foi possível criar o chamado. Tente novamente.")
            return redirect(url_for("criar_chamado"))

    categorias = conexao.execute(
        """
        SELECT *
        FROM categorias
        ORDER BY nome
        """
    ).fetchall()

    conexao.close()

    return render_template(
        "criar_chamado.html",
        categorias=categorias,
        cargo=session["usuario_cargo"],
        eh_tecnico=eh_tecnico(),
        eh_admin=eh_admin()
    )



# ASSUMIR CHAMADO

@app.route("/assumir-chamado", methods=["POST"])
def assumir_chamado():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    if not eh_tecnico():
        return redirect(url_for("meus_chamados"))

    chamado_id = request.form["chamado_id"]

    conexao = conectar_banco()

    conexao.execute(
        """
        UPDATE chamados
        SET
            tecnico_id = ?,
            data_atualizacao = CURRENT_TIMESTAMP
        WHERE id = ?
        """,
        (
            session["usuario_id"],
            chamado_id
        )
    )

    conexao.commit()
    conexao.close()

    return redirect(
        url_for(
            "chamado_detalhes",
            id=chamado_id
        )
    )


# ALTERAR STATUS DO CHAMADO

@app.route("/alterar-status", methods=["POST"])
def alterar_status():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    if not eh_tecnico():
        return redirect(url_for("meus_chamados"))

    chamado_id = request.form["chamado_id"]
    status_id = request.form["status_id"]

    conexao = conectar_banco()

    conexao.execute(
        """
        UPDATE chamados
        SET
            status_id = ?,
            data_atualizacao = CURRENT_TIMESTAMP
        WHERE id = ?
        """,
        (
            status_id,
            chamado_id
        )
    )

    conexao.commit()
    conexao.close()

    return redirect(
        url_for(
            "chamado_detalhes",
            id=chamado_id
        )
    )


# REGISTRAR ATENDIMENTO

@app.route("/registrar-atendimento", methods=["POST"])
def registrar_atendimento():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    if not eh_tecnico():
        return redirect(url_for("meus_chamados"))

    chamado_id = request.form["chamado_id"]
    observacao = request.form["observacao"]

    conexao = conectar_banco()

    conexao.execute(
        """
        INSERT INTO atendimentos
        (
            chamado_id,
            usuario_id,
            observacao
        )
        VALUES (?, ?, ?)
        """,
        (
            chamado_id,
            session["usuario_id"],
            observacao
        )
    )

    conexao.commit()
    conexao.close()

    return redirect(
        url_for(
            "chamado_detalhes",
            id=chamado_id
        )
    )



# DETALHES DO CHAMADO

@app.route("/chamado-detalhes")
def chamado_detalhes():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    chamado_id = request.args.get("id")

    if not chamado_id:
        return redirect(url_for("meus_chamados"))

    conexao = conectar_banco()

    chamado = conexao.execute(
        """
        SELECT
            chamados.id,
            chamados.titulo,
            chamados.descricao,
            chamados.prioridade,
            chamados.data_abertura,
            chamados.data_atualizacao,
            categorias.nome AS categoria,
            status_chamados.nome AS status,
            solicitante.nome AS solicitante,
            tecnico.nome AS tecnico
        FROM chamados
        INNER JOIN categorias
            ON chamados.categoria_id = categorias.id
        INNER JOIN status_chamados
            ON chamados.status_id = status_chamados.id
        INNER JOIN usuarios AS solicitante
            ON chamados.usuario_id = solicitante.id
        LEFT JOIN usuarios AS tecnico
            ON chamados.tecnico_id = tecnico.id
        WHERE chamados.id = ?
        """,
        (chamado_id,)
    ).fetchone()

    if not chamado:
        conexao.close()
        return redirect(url_for("meus_chamados"))

    # Verifica as permissões do usuário

    eh_funcionario = eh_tecnico()

    if not eh_funcionario:

        pertence_ao_usuario = conexao.execute(
            """
            SELECT id
            FROM chamados
            WHERE id = ?
            AND usuario_id = ?
            """,
            (chamado_id, session["usuario_id"])
        ).fetchone()

        if not pertence_ao_usuario:
            conexao.close()
            return redirect(url_for("meus_chamados"))

    # Busca os status disponíveis

    status_chamados = conexao.execute(
        """
        SELECT id, nome
        FROM status_chamados
        ORDER BY id
        """
    ).fetchall()

    # Busca os atendimentos

    atendimentos = conexao.execute(
        """
        SELECT
            atendimentos.observacao,
            atendimentos.data_atendimento,
            usuarios.nome AS usuario
        FROM atendimentos
        INNER JOIN usuarios
            ON atendimentos.usuario_id = usuarios.id
        WHERE atendimentos.chamado_id = ?
        ORDER BY atendimentos.data_atendimento ASC
        """,
        (chamado_id,)
    ).fetchall()

    # Busca as imagens anexadas ao chamado

    anexos = conexao.execute(
        """
        SELECT
            id,
            chamado_id,
            nome_arquivo,
            caminho_arquivo
        FROM anexos
        WHERE chamado_id = ?
        ORDER BY id ASC
        """,
        (chamado_id,)
    ).fetchall()

    conexao.close()

    return render_template(
        "chamado_detalhes.html",
        chamado=chamado,
        eh_funcionario=eh_funcionario,
        eh_tecnico=eh_tecnico(),
        eh_admin=eh_admin(),
        cargo=session["usuario_cargo"],
        status_chamados=status_chamados,
        atendimentos=atendimentos,
        anexos=anexos
    )



# USUARIOS

@app.route("/usuarios")
def usuarios():

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    # Somente administrador

    if not eh_admin():
        return redirect(url_for("inicio"))

    conexao = conectar_banco()

    usuarios = conexao.execute(
        """
        SELECT
            id,
            nome,
            email,
            cargo,
            setor,
            ativo
        FROM usuarios
        ORDER BY nome
        """
    ).fetchall()

    conexao.close()

    return render_template(
        "usuarios.html",
        usuarios=usuarios,
        cargo=session["usuario_cargo"],
        eh_tecnico=eh_tecnico(),
        eh_admin=eh_admin()
    )


# LOGOUT

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# EXECUTAR SISTEMA

if __name__ == "__main__":
    app.run(debug=True)

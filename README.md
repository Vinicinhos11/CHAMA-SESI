# 🔴 CHAMA SESI
### Sistema de Gerenciamento de Chamados Escolares

<p align="center">
  <img src="static/img/logo.png" alt="Logo CHAMA SESI" width="220">
</p>

<p align="center">
  <strong>Seu chamado, mais rápido e simples!</strong>
</p>

<p align="center">
  Uma plataforma desenvolvida para facilitar a comunicação entre alunos, funcionários e equipe técnica, centralizando solicitações e tornando o atendimento escolar mais organizado e eficiente.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
</p>

<p align="center">
  <a href="#-sobre-o-projeto">Sobre</a> •
  <a href="#-funcionalidades">Funcionalidades</a> •
  <a href="#-tecnologias">Tecnologias</a> •
  <a href="#-instalação">Instalação</a>
</p>

---

## 📌 Sobre o projeto

O **CHAMA SESI** é um sistema web de gerenciamento de chamados desenvolvido para atender às necessidades de uma instituição de ensino.

A proposta surgiu da ideia de facilitar a comunicação entre os alunos e os profissionais responsáveis pelo suporte escolar, permitindo que problemas relacionados à informática, internet, equipamentos e estrutura sejam registrados e acompanhados em um único ambiente.

Com a plataforma, os usuários podem abrir solicitações, acompanhar seu andamento e consultar os atendimentos realizados.

O sistema também conta com uma área destinada à equipe técnica e administrativa, oferecendo ferramentas para organizar, assumir e atualizar os chamados.

O projeto foi desenvolvido individualmente durante minha formação no curso Técnico em Desenvolvimento de Sistemas do SENAI.

## 🎯 Objetivo

Desenvolver uma solução digital que contribua para a organização dos atendimentos internos da escola, substituindo processos dispersos por uma plataforma centralizada, simples e acessível.

## 🚀 Funcionalidades

### 🔐 Autenticação e gerenciamento de usuários

- Cadastro de novos usuários.
- Login e logout.
- Controle de sessões.
- Diferenciação de permissões conforme o cargo.
- Área administrativa para gerenciamento de usuários.

### 📝 Gerenciamento de chamados

- Abertura de novos chamados.
- Seleção de categorias e prioridades.
- Identificação do local do problema.
- Descrição detalhada da solicitação.
- Acompanhamento dos chamados realizados.
- Visualização dos chamados da escola pela equipe técnica.

### 🛠️ Atendimento técnico

- Atribuição de chamados aos técnicos.
- Atualização do status das solicitações.
- Registro de observações e atendimentos.
- Identificação do solicitante e do responsável técnico.
- Consulta aos detalhes de cada chamado.

### 📎 Anexos

- Envio de imagens para complementar as solicitações.
- Suporte aos formatos JPG, JPEG, PNG e WEBP.
- Limite de upload de 5 MB por arquivo.
- Armazenamento dos arquivos vinculados aos chamados.

### 📊 Dashboard

- Total de chamados registrados.
- Quantidade de chamados em aberto.
- Total de chamados resolvidos.
- Quantidade de chamados do usuário.
- Listagem dos chamados recentes.
- Gráfico com a distribuição dos chamados por status.

## 👥 Controle de acesso

O sistema possui permissões diferenciadas de acordo com o cargo do usuário.

| Perfil | Permissões |
|---|---|
| Usuário | Abrir chamados e acompanhar suas próprias solicitações |
| Técnico | Visualizar chamados da escola, assumir solicitações e registrar atendimentos |
| Funcionário | Acessar a área de chamados e realizar atividades de atendimento |
| Administrador | Acesso administrativo e gerenciamento de usuários |

## 🧰 Tecnologias

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,flask,sqlite,html,css,js,git,github" alt="Tecnologias utilizadas">
</p>

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento do backend |
| Flask | Framework para aplicação web |
| SQLite | Banco de dados relacional |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização e responsividade |
| JavaScript | Funcionalidades interativas |
| Gunicorn | Servidor WSGI para produção |
| Git e GitHub | Versionamento e hospedagem do código |

## 🗄️ Banco de dados

O projeto utiliza **SQLite** para armazenar e relacionar as informações do sistema.

Principais tabelas:

| Tabela | Responsabilidade |
|---|---|
| usuarios | Cadastro e informações dos usuários |
| chamados | Registro das solicitações |
| categorias | Classificação dos chamados |
| status_chamados | Controle dos estados das solicitações |
| atendimentos | Registro dos atendimentos realizados |
| anexos | Referências dos arquivos enviados |
| historico_chamados | Estrutura para registros do histórico |

## 📁 Estrutura do projeto

```text
CHAMA-SESI/
│
├── static/
│   ├── img/
│   │   └── logo.png
│   ├── script.js
│   └── style.css
│
├── templates/
│   ├── cadastro.html
│   ├── chamado_detalhes.html
│   ├── chamados.html
│   ├── criar_chamado.html
│   ├── inicio.html
│   ├── login.html
│   ├── meus_chamados.html
│   └── usuarios.html
│
├── app.py
├── chama_sesi.db
├── requirements.txt
└── README.md
```

## ⚙️ Instalação

Siga as etapas abaixo para executar o projeto localmente.

### 1. Clone o repositório

```bash
git clone https://github.com/Vinicinhos11/CHAMA-SESI.git
```

### 2. Entre na pasta do projeto

```bash
cd CHAMA-SESI
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute a aplicação

```bash
python app.py
```

### 7. Acesse pelo navegador

```text
http://127.0.0.1:5000
```

## 📦 Dependências

O arquivo `requirements.txt` contém as dependências principais:

```text
Flask
Gunicorn
```

## 💡 Aprendizados e desenvolvimento

O desenvolvimento do CHAMA SESI proporcionou experiência prática em diferentes áreas do desenvolvimento de software:

- Desenvolvimento de aplicações web com Python e Flask.
- Criação e integração de banco de dados SQLite.
- Implementação de operações CRUD.
- Autenticação e gerenciamento de sessões.
- Controle de acesso por diferentes perfis.
- Relacionamento entre tabelas e consultas SQL.
- Manipulação e validação de arquivos enviados.
- Organização de projetos com templates.
- Desenvolvimento de interfaces com HTML, CSS e JavaScript.
- Versionamento de código utilizando Git e GitHub.

## 🔮 Melhorias futuras

- Implementação de notificações automáticas.
- Ampliação do histórico de alterações dos chamados.
- Melhorias nos filtros e nas pesquisas.
- Aprimoramento dos relatórios administrativos.
- Evolução das funcionalidades conforme as necessidades da instituição.

---

<p align="center">
  <strong>Desenvolvido por Vinicius Ferreira</strong>
</p>

<p align="center">
  Projeto acadêmico — Técnico em Desenvolvimento de Sistemas | SENAI
</p>

<p align="center">
  <img src="https://img.shields.io/badge/CHAMA_SESI-2026-C62828?style=for-the-badge" alt="CHAMA SESI 2026">
  <img src="https://img.shields.io/badge/Desenvolvido_com-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Desenvolvido com Python">
</p>

<p align="center">
  ❤️ Tecnologia a serviço da comunidade escolar.
</p>

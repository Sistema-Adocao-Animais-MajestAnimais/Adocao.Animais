<h1 align="center">🐾 MajestAnimais</h1>

<p align="center">
  <strong>Plataforma Web de Adoção e Conexão entre Pessoas e ONGs de adoção de Animais</strong>
</p>

<p align="center">
  O MajestAnimais é uma plataforma web desenvolvida para facilitar o processo de adoção responsável de animais, aproximando pessoas interessadas em adotar de instituições de proteção animal (ONGs).
</p>

--- 

##  Índice

* [Sobre o Projeto](#sobre-o-projeto)
* [Objetivo](#objetivo)
* [Status do Projeto](#status-do-projeto)
* [Funcionalidades](#funcionalidades)
* [Demonstração da Aplicação](#demonstração-da-aplicação)
* [Tecnologias Utilizadas](#tecnologias-utilizadas)
* [Pré-requisitos](#pré-requisitos)
* [Instalação e Configuração](#instalação-e-configuração)
* [Estrutura do Projeto](#estrutura-do-projeto)
* [Pessoas Contribuidoras](#pessoas-contribuidoras)
* [Conclusão](#conclusão)

---

##  Sobre o Projeto

O MajestAnimais é um sistema web voltado à adoção de animais, desenvolvido com o propósito de facilitar a comunicação entre pessoas interessadas em adotar e instituições responsáveis pelo acolhimento e cuidado desses animais.

A plataforma permite que os usuários visualizem animais disponíveis para adoção, conheçam as instituições cadastradas e estabeleçam contato para obter informações sobre o processo de adoção.

Além disso, o sistema oferece funcionalidades de gerenciamento para as instituições, permitindo a divulgação dos animais e a organização das solicitações de visitas.


---

##  Objetivo

O principal objetivo do **MajestAnimais** é promover a adoção responsável, utilizando a tecnologia como ferramenta para aproximar animais que precisam de um lar de pessoas dispostas a oferecer cuidado e proteção.

A proposta também busca facilitar a divulgação do trabalho das instituições e melhorar a comunicação entre ONGs e possíveis adotantes.

---

##  Status do Projeto

**Status:** Etapa de finalização e documentação.

O projeto encontra-se em sua etapa final, com desenvolvimento das funcionalidades, aplicação e finalização da documentação técnica.

---

##  Funcionalidades

O MajestAnimais reúne funcionalidades destinadas aos usuários e com instituições de proteção animal.

###  Gerenciamento de Usuários

- Cadastro de usuários.
- Autenticação e login.
- Acesso ao perfil do usuário.

###  Gerenciamento de Animais

- Cadastro de animais.
- Edição e exclusão de animais cadastrados.
- Visualização dos animais disponíveis para adoção.
- Consulta às informações e características dos animais.
- Atualização da situação do animal.

###  Instituições de Proteção Animal

- Cadastro de instituições.
- Consulta às instituições cadastradas.
- Pesquisa de instituições por nome e cidade.
- Visualização do perfil das instituições.

###  Agendamento de Visitas

- Solicitação de visitas para conhecer os animais.
- Seleção de data e horário.
- Organização dos agendamentos.

###  Comunicação

- Sistema de mensagens entre usuários e instituições.
- Conversas relacionadas ao processo de adoção.

###  Notificações

- Notificações sobre atividades e atualizações do sistema.
- Acompanhamento de informações importantes para os usuários.

---


##  Demonstração da Aplicação

Nesta seção serão apresentadas capturas de tela das principais interfaces do MajestAnimais, demonstrando a organização visual e o funcionamento das funcionalidades desenvolvidas.

- Página inicial.
![Página principal do sistema](prints/pagina-principal.png)

- Tela de login.
![Página de login do sistema](prints/login.png)
  
- Cadastro de usuário.
![Página do cadastro do usuário no sistema](prints/cadastro_usuario.png)

- Cadastro de ONGs.
![Página do cadastro de ONGs no sistema](prints/cadastro_instituicao.png)

- Pesquisa de animais.
![Página de pesquisa de animais no sistema](prints/pesquisa_pets.png)
  
- Pesquisa de instituições.
![Página de pesquisa de ONGs no sistema](prints/pesquisa_instituicoes.png)

- Perfil do animal.
![Página de perfil do animal no sistema](prints/perfil-animal_3.png)

- Perfil da instituição.
![Página de perfil da ONG no sistema](prints/perfil_ong_4.png)

- Agendamento de visitas.
![Página de agendamento de visita](prints/agendar-visita_3.png)

- Visualização de agendamentos.
![Página de visualizar os agendamentos de visita](prints/agendamentos.png)

- Perfil do usuário.
![Página de perfil do usuário no sistema](prints/perfil_usuario.png)

- Sistema de mensagens.
![Página de mensagem](prints/mensagens__ong=4.png)

- Notificações.
![Página de notificações](prints/notificacoes.png)
---

##  Tecnologias Utilizadas

As tecnologias utilizadas no desenvolvimento do MajestAnimais foram:

- **Python:** linguagem de programação utilizada no desenvolvimento da aplicação.
- **Django:** framework responsável pela estrutura e funcionamento do sistema.
- **HTML5:** estruturação das páginas.
- **CSS3:** estilização e organização visual da interface.
- **SQLite:** banco de dados utilizado no armazenamento das informações.
- **JavaScript:** utilizado nas interações da interface, quando aplicável.
- **Git:** controle de versões do projeto.
- **GitHub:** hospedagem do código-fonte e organização do desenvolvimento.

---

##  Pré-requisitos

Para executar o projeto localmente, é necessário possuir:

- Python 3.11 ou superior.
- Git instalado.
- Visual Studio Code ou outro editor de código.
- Navegador web.
- Terminal ou PowerShell.

---
##  Instalação e Configuração

Siga as etapas abaixo para obter e configurar o projeto em sua máquina.

### 1. Clonar o repositório

Abra o terminal e execute:

```bash
git clone https://github.com/Sistema-Adocao-Animais-MajestAnimais/Adocao.Animais.git

---

##  Pré-requisitos

Para executar o projeto localmente, é necessário possuir:

- Python 3.11 ou superior.
- Git instalado.
- Visual Studio Code ou outro editor de código.
- Navegador web.
- Terminal ou PowerShell.

---
##  Instalação e Configuração

Siga as etapas abaixo para obter e configurar o projeto em sua máquina.

### 1. Clonar o repositório

Abra o terminal e execute o comando:

```bash
git clone https://github.com/Sistema-Adocao-Animais-MajestAnimais/Adocao.Animais.git
```

### 2. Entrar na pasta do projeto

```bash
cd Adocao.Animais
```

### 3. Criar o ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

No Windows, utilizando PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```bash
pip install django pillow



##  Como Executar o Projeto

Após concluir a instalação e a configuração, siga os passos abaixo para executar a aplicação.

### 1. Aplicar as migrações do banco de dados

```bash
python manage.py migrate
```

### 2. Criar um superusuário (opcional)

Para acessar a área administrativa do Django, execute:

```bash
python manage.py createsuperuser
```

### 3. Iniciar o servidor de desenvolvimento

```bash
python manage.py runserver
```

### 4. Acessar a aplicação

Abra o navegador e acesse o endereço:

http://127.0.0.1:8000/

A aplicação estará disponível localmente para utilização.

---

##  Estrutura do Projeto

A organização principal do projeto segue a estrutura de uma aplicação Django:

```text
Adocao.Animais/
│
├── agendamentos/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── configuracao/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── consultas/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── core/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── usuarios/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── media/
│
├── prints/
│
├── static/
│
├── templates/
│
├── .gitignore
├── db.sqlite3
├── interacoes.js
├── manage.py
├── README.md
└── requirements.txt
```


---

##  Pessoas Contribuidoras

O MajestAnimais foi desenvolvido de forma colaborativa, com a participação dos integrantes responsáveis pelo planejamento, desenvolvimento, implementação das funcionalidades e documentação do sistema.

**Integrantes:**

- Francisco Guilherme Alves Elias
- Luma Maria Andrade Bandeira

---

##  Conclusão

O MajestAnimais representa a aplicação dos conhecimentos adquiridos durante o desenvolvimento de sistemas web, integrando programação, banco de dados, desenvolvimento de interfaces e controle de versões.

Mais do que uma aplicação tecnológica, o projeto busca contribuir para a divulgação da adoção responsável e facilitar a conexão entre pessoas e instituições de proteção animal.

<p align="center">
  <strong>MajestAnimais — Conectando animais a novos lares! 🐾</strong>
</p>

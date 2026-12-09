<h1 align="center">🐾 MajestAnimais</h1>

<p align="center">
  <strong>Plataforma Web de Adoção e Conexão entre Pessoas e ONGs de adoção de Animais</strong>
</p>

<p align="center">
  O MajestAnimais é uma plataforma web desenvolvida para facilitar o processo de adoção responsável de animais, aproximando pessoas interessadas em adotar de instituições de proteção animal (ONGs).
</p>

---

## Índice

* [Sobre o Projeto](#sobre-o-projeto)
* [Objetivo](#objetivo)
* [Status do Projeto](#status-do-projeto)
* [Funcionalidades](#funcionalidades)
* [Demonstração da Aplicação](#demonstração-da-aplicação)
* [Tecnologias Utilizadas](#tecnologias-utilizadas)
* [Pré-requisitos](#pré-requisitos)
* [Instalação e Configuração](#instalação-e-configuração)
* [Como Executar o Projeto](#como-executar-o-projeto)
* [Estrutura do Projeto](#estrutura-do-projeto)
* [Pessoas Contribuidoras](#pessoas-contribuidoras)
* [Conclusão](#conclusão)

---

## Sobre o Projeto
O MajestAnimais é um sistema web voltado à adoção de animais, facilitando a comunicação entre adotantes e instituições de acolhimento. A plataforma permite visualizar pets disponíveis, conhecer ONGs e gerenciar solicitações de visitas e mensagens.

## Objetivo
Promover a adoção responsável por meio da tecnologia, aproximando animais que precisam de um lar de novos tutores e dando visibilidade ao trabalho das ONGs.

## Status do Projeto
**Status:** Etapa de finalização e documentação.

## Funcionalidades
* **Gerenciamento de Usuários:** Cadastro, autenticação e perfil.
* **Gerenciamento de Animais:** Cadastro, edição, exclusão e consulta de pets.
* **Instituições de Proteção Animal:** Cadastro, pesquisa por nome/cidade e perfis de ONGs.
* **Agendamento de Visitas:** Solicitação e controle de datas/horários.
* **Comunicação e Notificações:** Sistema de mensagens e avisos do sistema.

## Demonstração da Aplicação

Nesta seção são apresentadas capturas de tela das principais interfaces do MajestAnimais, incluindo:
- **Página principal e Login:** `prints/pagina-principal.png`, `prints/login.png`
- **Cadastros e Perfis:** `prints/cadastro_usuario.png`, `prints/cadastro_instituicao.png`, `prints/perfil-animal_3.png`, `prints/perfil_ong_4.png`, `prints/perfil_usuario.png`
- **Buscas e Agendamentos:** `prints/pesquisa_pets.png`, `prints/pesquisa_instituicoes.png`, `prints/agendar-visita_3.png`, `prints/agendamentos.png`
- **Interação e Alertas:** `prints/mensagens__ong=4.png`, `prints/notificacoes.png`

## Tecnologias Utilizadas
Python, Django, HTML5, CSS3, SQLite, JavaScript, Git e GitHub.

## Pré-requisitos
* Python 3.11 ou superior
* Git instalado
* Editor de código (ex: VS Code)
* Navegador web e Terminal/PowerShell

## Instalação e Configuração

```bash
git clone https://github.com/Sistema-Adocao-Animais-MajestAnimais/Adocao.Animais.git

```
No Windows (PowerShell):
```powershell
.\venv\Scripts\Activate.ps1
```
Instalar dependências:
```bash
pip install django pillow
```

## Como Executar o Projeto

```bash
python manage.py migrate
python manage.py createsuperuser  # Opcional
python manage.py runserver
```
Acesse no navegador: `http://127.0.0.1:8000/`

## Estrutura do Projeto
Organização padrão Django contemplando os diretórios `agendamentos/`, `configuracao/`, `consultas/`, `core/`, `usuarios/`, arquivos de mídia e estáticos.

## Pessoas Contribuidoras
* Francisco Guilherme Alves Elias
* Luma Maria Andrade Bandeira

## Conclusão
Projeto desenvolvido para integrar conhecimentos de desenvolvimento web, banco de dados e controle de versão em prol da causa animal.

<p align="center">
  <strong>MajestAnimais — Conectando animais a novos lares! 🐾</strong>
</p>

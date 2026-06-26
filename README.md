# 🐾 Adoção de Pets

Sistema web desenvolvido em **Python** e **Django** para automatizar o processo de adoção de animais, conectando doadores, ONGs e pessoas interessadas em adotar um pet.

---

## 📖 Sobre o Projeto

O sistema **Adoção de Pets** foi desenvolvido como projeto da disciplina **Programação Web com Python e Django**, com o objetivo de facilitar o gerenciamento do processo de adoção de animais.

A plataforma permite que organizações e doadores cadastrem animais disponíveis para adoção, enquanto usuários interessados podem pesquisar pets, visualizar informações detalhadas e solicitar uma adoção.

---

## 🎯 Objetivos

* Automatizar o processo de adoção de animais.
* Centralizar o cadastro de pets disponíveis.
* Facilitar a comunicação entre doadores e adotantes.
* Manter o histórico de cada animal.
* Gerar relatórios para acompanhamento das adoções.

---

# ✨ Funcionalidades

* ✅ Cadastro de Pets
* ✅ Gerenciamento de Pets
* ✅ Cadastro de Usuários
* ✅ Login e Autenticação
* ✅ Solicitação de Adoção
* ✅ Controle do Status da Adoção
* ✅ Histórico Médico e Vacinação
* ✅ Busca de Pets
* ✅ Painel Administrativo
* ✅ Relatórios de Adoção

---

# 👥 Tipos de Usuários

## Administrador

* Gerenciar usuários
* Gerenciar pets
* Aprovar solicitações
* Gerar relatórios
* Administração completa do sistema

## Doador / ONG

* Cadastrar pets
* Atualizar informações
* Gerenciar solicitações recebidas
* Acompanhar adoções

## Interessado em Adotar

* Pesquisar animais
* Visualizar detalhes dos pets
* Enviar solicitação de adoção
* Acompanhar o status da solicitação

---

# 📋 Requisitos Funcionais

* Cadastro e gerenciamento de pets
* Sistema de autenticação
* Busca por espécie, raça, idade e porte
* Controle das solicitações de adoção
* Histórico médico dos animais
* Relatórios e estatísticas

---

# ⚙️ Requisitos Não Funcionais

* Interface responsiva
* Código organizado e documentado
* Tempo de resposta inferior a 2 segundos
* Segurança utilizando recursos do Django
* Arquitetura escalável
* Compatível com desktop e dispositivos móveis

---

# 🛠 Tecnologias Utilizadas

* Python
* Django
* HTML5
* CSS3
* Bootstrap
* JavaScript
* SQLite
* PostgreSQL (compatível)
* Git
* GitHub

---

# 📁 Estrutura do Projeto

```text
Projeto-Adocao-Pets/
│
├── pets/
├── usuarios/
├── templates/
├── static/
├── media/
├── db.sqlite3
├── manage.py
└── README.md
```

---

# 🚀 Como Executar o Projeto

## Clone o repositório

```bash
git clone https://github.com/Leandrolrb/Adocao-Pets.git
```

## Acesse a pasta

```bash
cd Adocao-Pets
```

## Crie um ambiente virtual

### Windows

```bash
python -m venv .venv
```

Ative o ambiente:

```bash
.venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## Instale as dependências

```bash
pip install -r requirements.txt
```

---

## Execute as migrações

```bash
python manage.py migrate
```

---

## Inicie o servidor

```bash
python manage.py runserver
```

Abra no navegador:

```
http://127.0.0.1:8000/
```

---

# 📸 Telas do Sistema

Adicione aqui capturas de tela do sistema.

* Tela Inicial
* Login
* Cadastro de Pets
* Lista de Pets
* Painel Administrativo

---

# 📌 Escopo

### Desenvolvido

* Cadastro de pets
* Cadastro de usuários
* Solicitações de adoção
* Histórico médico
* Busca de animais
* Relatórios

### Não desenvolvido

* Integração com clínicas veterinárias
* Pagamentos
* GPS
* Redes sociais
* Inteligência artificial para recomendação

---

# 📚 Disciplina

**Programação Web com Python e Django**

---

# 👨‍💻 Desenvolvedor

**Leandro Rener Bracho**

---

# 📄 Licença

Projeto desenvolvido para fins acadêmicos.

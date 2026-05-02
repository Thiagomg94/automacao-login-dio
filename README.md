# DIO Login Automation

Automação de login na plataforma [DIO](https://www.dio.me/) utilizando Selenium WebDriver com Python.

---

## Pré-requisitos

- Python 3.10+
- Google Chrome instalado
- ChromeDriver compatível com a versão do seu Chrome

---

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com base no `.env.example`:

```bash
cp .env.example .env
```

Preencha com suas credenciais:

```env
EMAIL=seu_email@exemplo.com
SENHA=sua_senha
```

---

## Como executar

Com o ambiente virtual ativado, rode:

```bash
python automacao.py
```

---

## Estrutura do projeto

```
.
├── automacao.py       # Script principal de automação
├── .env               # Credenciais (não versionado)
├── .env.example       # Modelo de variáveis de ambiente
├── .gitignore         # Arquivos ignorados pelo Git
├── requirements.txt   # Dependências do projeto
└── README.md
```

---

## Gerando o requirements.txt

Para gerar o arquivo de dependências do projeto, com o ambiente virtual ativado execute:

```bash
pip freeze > requirements.txt
```

---

## Segurança

As credenciais são armazenadas em um arquivo `.env` que **não é versionado** pelo Git. Nunca compartilhe ou commite esse arquivo.

---

## Tecnologias utilizadas

- [Python](https://www.python.org/)
- [Selenium](https://www.selenium.dev/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
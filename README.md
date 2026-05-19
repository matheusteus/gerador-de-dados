# 🤖 Gerador de Dados

Robô de automação (RPA) que preenche formulários do Google Forms com dados falsos e aleatórios, focado em geração de dados para análise e estudos.

---

## 💡 O que ele faz

- Preenche automaticamente um formulário do Google Forms com os campos: **Nome**, **E-mail** e **Celular**
- Aleatoriza os dados a cada resposta
- Gera 10 respostas por rodada
- Exibe os dados gerados em formato de tabela no terminal
- Roda em segundo plano, sem abrir janela do navegador

---

## 🛠️ Tecnologias utilizadas

- [Python 3.11](https://www.python.org/)
- [Selenium](https://pypi.org/project/selenium/) — automação do navegador
- [WebDriver Manager](https://pypi.org/project/webdriver-manager/) — gerenciamento automático do ChromeDriver
- [Faker](https://pypi.org/project/faker/) — geração de dados falsos em pt-BR
- [Tabulate](https://pypi.org/project/tabulate/) — exibição de dados em tabela no terminal

---

## ▶️ Como usar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/gerador-de-dados.git
cd gerador-de-dados
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o formulário

Abra o arquivo `rpa.py` e substitua o link pelo do seu Google Forms:

```python
site.get('https://docs.google.com/forms/...')
```

> ⚠️ **Importante:** o formulário precisa ter exatamente os campos **Nome**, **E-mail** e **Celular**, nessa ordem. Caso contrário, o robô não vai encontrar os campos corretamente.

### 5. Execute o robô

```bash
python rpa.py
```

---

## 📋 Menu

Ao iniciar, o terminal exibe um menu interativo com as opções:

```
--- Gerador de Dados ---

--- 1. Gerar dados ---
--- 2. Exibir dados ---
--- 3. Sair ---
```

---

## ⚠️ Requisitos

- Google Chrome instalado na máquina
- Python 3.10 ou superior
- Conexão com a internet

---

## 📄 Licença

Projeto de uso pessoal. Todos os direitos reservados.

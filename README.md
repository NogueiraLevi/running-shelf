# 🏃‍♂️ Running Shelf (Estante de Corridas)

> Uma plataforma de gestão gamificada para registro e análise de performance em corridas de rua, desenvolvida com foco em estruturação de dados e automação.

## 🎯 Sobre o Projeto
O **Running Shelf** nasceu da necessidade real de centralizar o histórico de corridas (distância, pace, companhias e data), saindo do formato engessado de planilhas para um sistema interativo e visual. O objetivo do projeto é construir uma arquitetura sólida, utilizando práticas de mercado, que permita não apenas a visualização de dados via dashboard, mas que também esteja preparada para integrações e automações futuras.

## 🛠️ Stack Tecnológica
* **Linguagem:** Python 3.x
* **Banco de Dados:** PostgreSQL
* **Front-end / Dashboard:** Streamlit
* **Automação (Roadmap):** n8n (Integração Low-code)
* **Controle de Versão:** Git & GitHub (Metodologia Ágil via Kanban)

## ⚙️ Arquitetura e Funcionalidades
- **A Estante (Mural Gamificado):** Visualização em cards de todas as corridas concluídas, destacando KM e Pace médio.
- **Formulário de Registro:** Interface para persistência de novos dados diretamente no banco relacional.
- **Analytics:** Histórico estruturado para acompanhamento de evolução de ritmo (pace) ao longo do tempo.

## 🚀 Como Executar o Projeto Localmente

### Pré-requisitos
- Python 3.8+
- PostgreSQL rodando localmente
- Git

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/SEU_USUARIO/nome-do-repositorio.git
   cd nome-do-repositorio
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   # Windows
   python -m venv venv
   source venv/Scripts/activate
   
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configuração do Banco de Dados:**
   - Crie um banco de dados no PostgreSQL chamado `estante_corridas`.
   - Crie um arquivo `.env` na raiz do projeto com as suas credenciais:
     ```env
     DB_HOST=localhost
     DB_PORT=5432
     DB_NAME=estante_corridas
     DB_USER=postgres
     DB_PASSWORD=sua_senha
     ```

5. **Inicie a Aplicação:**
   ```bash
   streamlit run app.py
   ```
## 📄 Licença
Este projeto está sob a licença MIT. Sinta-se à vontade para utilizá-lo e adaptá-lo.

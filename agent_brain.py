import os
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
import sqlite3
from compliance_engine import check_exposure

# Configuração robusta para carregar o arquivo .env
dotenv_path = Path(__file__).resolve().parent / '.env'
load_dotenv(dotenv_path=dotenv_path)

# Configuração da API
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError(f"A chave de API não foi encontrada no arquivo: {dotenv_path}")

genai.configure(api_key=api_key)

def get_compliance_rules():
    """Busca as regras do banco para passar como contexto ao LLM"""
    conn = sqlite3.connect('prudens_finance.db')
    cursor = conn.cursor()
    cursor.execute("SELECT tipo_regra, alvo, limite_percentual FROM regras_risco")
    regras = cursor.fetchall()
    conn.close()
    return regras

def ask_prudens(user_query):
    # 1. Coleta os dados
    total, exposicao = check_exposure()
    regras = get_compliance_rules()

    # 2. Formata o contexto
    contexto = f"""
    Dados da Carteira:
    Patrimônio Total: R$ {total:.2f}
    Exposição Atual: {exposicao}

    Regras de Risco (Compliance):
    {regras}
    """

    # 3. Configura a Auditora (System Prompt)
    system_prompt = """
    Você é a Prudens, uma auditora financeira de alta precisão. 
    Sua regra de ouro é: se o dado não estiver no contexto provido, responda 'Dados indisponíveis' 
    e não tente inferir. Você nunca fornece conselhos subjetivos de investimento (ex: "compre isso"), 
    apenas relata desvios de compliance e cálculos matemáticos de exposição.
    Se a exposição exceder o limite de alguma regra, alerte claramente sobre o descumprimento.
    """

    # 4. Chama a IA (Modelo atualizado para um disponível na sua conta)
    try:
        model = genai.GenerativeModel('models/gemini-2.0-flash-lite', system_instruction=system_prompt)
        full_prompt = f"{contexto}\n\nPergunta do Usuário: {user_query}"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"Erro de conexão: {e}. (Dica: tente novamente em alguns instantes ou verifique sua cota no Google AI Studio)"


if __name__ == "__main__":
    print(ask_prudens("Como está minha conformidade de risco hoje?"))
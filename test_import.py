from compliance_engine import check_exposure

try:
    print("Sucesso! O Python encontrou a função.")
    # Isso vai tentar rodar a função só para testar
    total, exp = check_exposure()
    print("Função rodou perfeitamente.")
except Exception as e:
    print(f"Erro ao importar: {e}")
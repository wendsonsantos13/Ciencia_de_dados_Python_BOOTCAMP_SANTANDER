import os
import json
import pandas as pd

# ============================================================
# Funções auxiliares robustas
# ============================================================


def load_json_as_df(filepath):
    """Carrega um JSON em um DataFrame Pandas com tratamento de erros."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Arquivo não encontrado: {filepath}")

    try:
        df = pd.read_json(filepath, encoding="utf-8")
        if df.empty:
            raise ValueError("O arquivo JSON está vazio ou inválido.")
        return df
    except ValueError as e:
        raise ValueError(f"Erro ao converter JSON para DataFrame: {e}")
    except Exception as e:
        raise RuntimeError(f"Erro inesperado ao carregar {filepath}: {e}")


def save_df_as_json(df, filepath):
    """Salva um DataFrame em JSON com tratamento de erros."""
    try:
        df.to_json(filepath, orient="records", force_ascii=False, indent=2)
    except Exception as e:
        raise RuntimeError(f"Erro ao salvar JSON em {filepath}: {e}")


def save_df_as_csv(df, filepath):
    """Salva um DataFrame em CSV com tratamento de erros."""
    try:
        df.to_csv(filepath, index=False)
    except Exception as e:
        raise RuntimeError(f"Erro ao salvar CSV: {e}")


def update_user(user):
    """Mock que simula uma chamada PUT para atualizar usuário."""
    try:
        print(f"Atualizando usuário ID={user.get('id')} ...")
        return True
    except Exception:
        return False


# ============================================================
# Pipeline ETL usando Pandas
# ============================================================

def process_users_pandas(input_json, output_transformed, output_final_json, output_final_csv):

    print("\n=== INICIANDO PIPELINE ETL ROBUSTA COM PANDAS ===\n")

    # 1. Extract
    try:
        df = load_json_as_df(input_json)
        print(f"[OK] Arquivo carregado: {input_json}")
    except Exception as e:
        print(f"[FALHA] {e}")
        return

    # 2. Transform
    messages = {
        "Silvia": "Silvia, você está administrando muito bem suas finanças. Que tal transformar uma parte desse saldo em investimento para acelerar seu patrimônio?",
        "Elaine": "Elaine, sua organização financeira está exemplar. Considere investir uma parte do valor disponível para construir um futuro ainda mais sólido.",
        "Girlayne": "Girlayne, sua reserva está saudável. Aproveite esse momento para iniciar um investimento e potencializar seus resultados."
    }

    try:
        # Se o campo "name" não existir, cria um padrão
        if "name" not in df.columns:
            df["name"] = "Usuário Desconhecido"

        # Criar coluna com mensagens personalizadas
        df["news"] = df.apply(lambda row: [{
            "id": row.name + 1,
            "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/investments.svg",
            "description": messages.get(row["name"], "Aproveite nossas novas opções de investimento!")
        }], axis=1)

        print("[OK] Transformações aplicadas com sucesso.\n")

    except Exception as e:
        print(f"[FALHA] Erro durante transformação: {e}")
        return

    # 3. Load – exportar transformados
    try:
        save_df_as_json(df, output_transformed)
        print(f"[OK] Arquivo transformado salvo: {output_transformed}")
    except Exception as e:
        print(f"[FALHA] {e}")
        return

    # Exibir preview
    print("\n=== PREVIEW DO JSON TRANSFORMADO ===\n")
    print(df.head().to_json(orient="records", force_ascii=False, indent=2))
    print("\n")

    # Converter DataFrame para dict (necessário para simular PUT)
    users_list = df.to_dict(orient="records")

    # Simulação de carga (PUT)
    print("=== LOAD: SIMULAÇÃO DE ATUALIZAÇÃO DOS USUÁRIOS ===\n")
    for user in users_list:
        success = update_user(user)
        print(f"User {user.get('name')} updated? {success}!\n")

    # Salvar versão final da pipeline
    try:
        save_df_as_json(df, output_final_json)
        save_df_as_csv(df, output_final_csv)
        print(
            f"[OK] Arquivos finais salvos:\n- {output_final_json}\n- {output_final_csv}")
    except Exception as e:
        print(f"[FALHA] {e}")
        return


# ============================================================
# Execução
# ============================================================

if __name__ == "__main__":
    INPUT_JSON = "users_mock.json"
    OUTPUT_TRANSFORMED = "user_mock_transformed.json"
    OUTPUT_FINAL_JSON = "user_mock_final.json"
    OUTPUT_FINAL_CSV = "user_mock_final.csv"

    process_users_pandas(INPUT_JSON, OUTPUT_TRANSFORMED,
                         OUTPUT_FINAL_JSON, OUTPUT_FINAL_CSV)

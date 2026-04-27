import pandas as pd
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "raw" / "avaliacao_disciplina"
PROCESSED_PATH = BASE_DIR / "data" / "processed" / "avaliacao_disciplina"

QUESTIONS_PATH = BASE_DIR / "metadata" / "avaliacao_disciplina" / "questions.json"
LIKERT_PATH = BASE_DIR / "metadata" / "avaliacao_disciplina" / "likert_scale.json"

def load_metadata():
    with open(QUESTIONS_PATH, encoding="utf-8") as f:
        questions = json.load(f)

    with open(LIKERT_PATH, encoding="utf-8") as f:
        likert = json.load(f)

    return questions, likert

def extract():
    files = list(RAW_PATH.glob("*.csv"))
    
    if not files:
        raise Exception("Nenhum CSV encontrado em data/raw")

    df_list = [pd.read_csv(f, sep=";") for f in files]
    df = pd.concat(df_list, ignore_index=True)

    return df

def transform(df, questions, likert):
    df = df.copy()

    df.columns = df.columns.str.strip()

    df["descricao_questao"] = df["Questão"].map(questions)

    def calcular_media(row):
        total = 0
        respostas = 0

        for key, meta in likert.items():
            qtd = row[key]
            peso = meta["value"]

            total += qtd * peso
            respostas += qtd

        return round(total / respostas, 2) if respostas > 0 else None

    df["media"] = df.apply(calcular_media, axis=1)

    return df

def load(df):
    output_path = PROCESSED_PATH / "avaliacao_disciplina_tratada.csv"
    df.to_csv(output_path, index=False, encoding="utf-8")
    print(f"Arquivo salvo em: {output_path}")

def main():
    df = extract()
    questions, likert = load_metadata()
    df = transform(df, questions, likert)
    load(df)

if __name__ == "__main__":
    main()
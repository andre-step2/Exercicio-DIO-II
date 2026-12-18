"""Cria arquivos fictícios dentro da pasta local lab_data/."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "lab_data"

SAMPLES = {
    "documento_teste.txt": "Documento fictício para o laboratório de segurança.\n",
    "anotacoes_teste.txt": "Anotações sem dados pessoais ou informações reais.\n",
    "leia_me_teste.txt": "Arquivo descartável criado pelo projeto.\n",
}

def main():
    LAB.mkdir(exist_ok=True)
    for name, content in SAMPLES.items():
        path = LAB / name
        if path.exists():
            print(f"[PULADO] {path.name} já existe; não será sobrescrito.")
        else:
            path.write_text(content, encoding="utf-8")
            print(f"[CRIADO] {path.relative_to(ROOT)}")
    print("\nConcluído. Todos os arquivos são fictícios.")

if __name__ == "__main__":
    main()

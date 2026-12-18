"""Demonstração visível: registra somente texto digitado neste prompt."""
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "lab_data"
OUTPUT = LAB / "registro_teclado_demo.txt"

def main():
    LAB.mkdir(exist_ok=True)
    print("DEMONSTRAÇÃO CONSENTIDA DE ENTRADA DE TECLADO")
    print("Este programa NÃO monitora outros aplicativos nem captura globalmente.")
    print("Digite apenas texto fictício. Digite SAIR para encerrar.\n")

    lines = []
    while True:
        try:
            value = input("Texto de demonstração: ")
        except (EOFError, KeyboardInterrupt):
            print("\nSessão encerrada.")
            break
        if value.strip().upper() == "SAIR":
            break
        lines.append(value)

    if lines:
        with OUTPUT.open("a", encoding="utf-8") as f:
            f.write(f"\n--- Sessão {datetime.now().isoformat(timespec='seconds')} ---\n")
            for line in lines:
                f.write(line + "\n")
        print(f"Registro local salvo em: {OUTPUT.relative_to(ROOT)}")
    else:
        print("Nenhuma entrada registrada.")

if __name__ == "__main__":
    main()

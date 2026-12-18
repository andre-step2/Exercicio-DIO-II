"""Recupera somente arquivos .enc diretamente dentro de lab_data/."""
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

ROOT = Path(__file__).resolve().parents[1]
LAB = (ROOT / "lab_data").resolve()
KEY_FILE = ROOT / "keys" / "lab.key"
EXT = ".enc"

def main():
    if not KEY_FILE.is_file():
        raise SystemExit("Chave não encontrada em keys/lab.key. Recuperação impossível sem a chave correta.")
    if not LAB.is_dir() or LAB.parent != ROOT:
        raise SystemExit("Pasta de laboratório inválida. Operação cancelada.")

    candidates = [p for p in LAB.iterdir() if p.is_file() and p.name.endswith(EXT)]
    if not candidates:
        print("Nenhum arquivo criptografado encontrado.")
        return

    print(f"ALVO FIXO: {LAB}")
    print(f"Arquivos para recuperar: {len(candidates)}")
    if input('Para recuperar, digite RECUPERAR: ').strip() != "RECUPERAR":
        print("Operação cancelada.")
        return

    cipher = Fernet(KEY_FILE.read_bytes())
    for path in candidates:
        if path.is_symlink() or path.resolve().parent != LAB:
            print(f"[IGNORADO] Caminho não permitido: {path.name}")
            continue
        original = path.with_name(path.name[:-len(EXT)])
        if original.exists():
            print(f"[IGNORADO] O original já existe: {original.name}")
            continue
        try:
            plaintext = cipher.decrypt(path.read_bytes())
        except InvalidToken:
            print(f"[ERRO] Chave inválida ou arquivo alterado: {path.name}")
            continue
        original.write_bytes(plaintext)
        path.unlink()
        print(f"[RECUPERADO] {original.name}")

    print("\nRecuperação concluída. Confira o conteúdo dos arquivos.")

if __name__ == "__main__":
    main()

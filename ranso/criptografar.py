"""Criptografia demonstrativa restrita exclusivamente a lab_data/."""
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

ROOT = Path(__file__).resolve().parents[1]
LAB = (ROOT / "lab_data").resolve()
KEY_DIR = ROOT / "keys"
KEY_FILE = KEY_DIR / "lab.key"
EXT = ".enc"

def load_or_create_key():
    KEY_DIR.mkdir(exist_ok=True)
    if KEY_FILE.exists():
        return KEY_FILE.read_bytes()
    key = Fernet.generate_key()
    KEY_FILE.write_bytes(key)
    try:
        KEY_FILE.chmod(0o600)
    except OSError:
        pass
    print(f"[CHAVE] Nova chave criada em: {KEY_FILE.relative_to(ROOT)}")
    return key

def main():
    if not LAB.is_dir() or LAB.parent != ROOT:
        raise SystemExit("Pasta de laboratório inválida. Operação cancelada.")
    candidates = [p for p in LAB.iterdir() if p.is_file() and not p.name.endswith(EXT)]
    if not candidates:
        print("Nenhum arquivo de teste para criptografar.")
        return

    print(f"ALVO FIXO: {LAB}")
    print(f"Arquivos encontrados: {len(candidates)}")
    print("ATENÇÃO: use apenas os arquivos fictícios criados para este laboratório.")
    if input('Para continuar, digite SIM: ').strip() != "SIM":
        print("Operação cancelada.")
        return

    cipher = Fernet(load_or_create_key())
    for path in candidates:
        # Defesa adicional contra links simbólicos e caminhos fora do laboratório.
        if path.is_symlink() or path.resolve().parent != LAB:
            print(f"[IGNORADO] Caminho não permitido: {path.name}")
            continue
        data = path.read_bytes()
        encrypted_path = path.with_name(path.name + EXT)
        if encrypted_path.exists():
            print(f"[IGNORADO] Destino já existe: {encrypted_path.name}")
            continue
        encrypted_path.write_bytes(cipher.encrypt(data))
        path.unlink()
        print(f"[CRIPTOGRAFADO] {path.name} -> {encrypted_path.name}")

    print("\nDemonstração concluída. Consulte ransomware/mensagem_resgate.txt.")
    print("Mantenha a chave keys/lab.key para conseguir recuperar os arquivos.")

if __name__ == "__main__":
    main()

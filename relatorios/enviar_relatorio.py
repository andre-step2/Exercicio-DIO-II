"""Envia por SMTP apenas um relatório digitado pelo operador; nunca envia logs."""
import os
import smtplib
from email.message import EmailMessage

def main():
    print("Envio opcional de RELATÓRIO NÃO SENSÍVEL.")
    print("Este script não lê nem anexa o arquivo de registro de teclado.")
    if input("Deseja preparar um envio? Digite SIM: ").strip() != "SIM":
        print("Cancelado.")
        return

    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    user = os.getenv("SMTP_USER")
    password = os.getenv("SMTP_PASSWORD")
    sender = os.getenv("SMTP_FROM", user or "")
    recipient = os.getenv("SMTP_TO")
    if not all([host, user, password, sender, recipient]):
        raise SystemExit("Configure SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, SMTP_FROM e SMTP_TO.")

    subject = input("Assunto do relatório: ").strip() or "Relatório do laboratório"
    body = input("Resumo não sensível do teste: ").strip()
    if not body:
        raise SystemExit("Relatório vazio; nada enviado.")

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body + "\n\nEnviado manualmente pelo laboratório educacional.")

    if input(f"Confirma o envio para {recipient}? Digite ENVIAR: ").strip() != "ENVIAR":
        print("Envio cancelado.")
        return

    with smtplib.SMTP(host, port, timeout=20) as server:
        server.starttls()
        server.login(user, password)
        server.send_message(msg)
    print("Relatório enviado.")

if __name__ == "__main__":
    main()

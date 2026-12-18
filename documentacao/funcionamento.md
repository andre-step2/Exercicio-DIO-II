# Funcionamento técnico

## Ransomware simulado

O projeto utiliza Fernet, da biblioteca `cryptography`. Fernet fornece criptografia simétrica autenticada: o conteúdo só pode ser recuperado com a chave correta e alterações no conteúdo criptografado são detectadas.

Fluxo:
1. `criar_arquivos.py` cria arquivos fictícios em `lab_data/`.
2. `criptografar.py` lista somente arquivos diretamente nessa pasta, solicita confirmação explícita, cifra os dados e grava a extensão `.enc`.
3. `descriptografar.py` solicita confirmação, valida a chave e restaura os arquivos.

A chave é armazenada localmente em `keys/lab.key` apenas para simplificar o exercício. Em um sistema real, uma chave não deve ficar junto dos dados protegidos. O `.gitignore` impede que a chave seja incluída acidentalmente no Git.

## Keylogger didático

`captura_teclas.py` usa `input()` para receber texto que o próprio participante digita conscientemente no terminal. Não usa bibliotecas de captura global, não inicia em segundo plano e informa claramente o que está fazendo.

## Relatório por e-mail

`enviar_relatorio.py` envia apenas um resumo digitado manualmente pelo operador, após duas confirmações. Não acessa o registro do teclado e não anexa dados capturados.

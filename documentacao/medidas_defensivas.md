# Medidas de prevenção e defesa

## Antivírus e EDR
- Manter proteção em tempo real e assinaturas atualizadas.
- Investigar alertas de alteração em massa de arquivos.
- Aplicar regras de redução de superfície de ataque quando disponíveis.

## Firewall e rede
- Bloquear conexões de entrada não necessárias.
- Restringir conexões de saída por aplicação e destino.
- Segmentar redes para limitar o alcance de um incidente.

## Sandboxing
- Analisar arquivos suspeitos em ambiente isolado, descartável e sem acesso a dados reais.
- Evitar pastas compartilhadas, credenciais reais e clipboard compartilhado durante testes.
- Reverter snapshots após cada experimento.

## Backup e recuperação
- Manter cópias offline ou imutáveis, com credenciais separadas.
- Seguir a estratégia 3-2-1: três cópias, dois tipos de mídia, uma cópia fora do ambiente principal.
- Testar a restauração regularmente.

## Conscientização
- Desconfiar de anexos inesperados e solicitações urgentes.
- Conferir remetente, domínio e endereço de links.
- Nunca habilitar macros ou executar anexos sem validação.
- Reportar mensagens suspeitas ao time responsável.

## Resposta a incidentes
1. Isolar o equipamento afetado da rede, sem desligá-lo automaticamente se houver necessidade de preservar evidências.
2. Acionar a equipe responsável.
3. Preservar logs e evidências conforme a política da organização.
4. Identificar escopo e vetor inicial.
5. Erradicar a ameaça e corrigir a causa.
6. Restaurar de backups verificados.
7. Documentar lições aprendidas.

## Conclusão

A prevenção depende de camadas complementares: tecnologia, processos e comportamento humano. Backups testados e privilégios mínimos reduzem o impacto, enquanto monitoramento e resposta rápida ajudam a conter incidentes.

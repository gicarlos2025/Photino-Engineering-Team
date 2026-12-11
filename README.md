# Photino Engineering Team 1.0.0
Equipe tecnológica independente para desenvolvimento de produtos desktop em VB.NET + Photino. Não é aplicação final, nem serviço autônomo em segundo plano. Agentes Codex configurados por TOML; skills em Markdown; coordenação pelo agente principal sob supervisão humana.
## Uso
1. Extraia este repositório em diretório próprio e versione no Git se desejar.
2. Em Debian, execute `python3 scripts/integrate.py /caminho/projeto` para prévia e `python3 scripts/integrate.py /caminho/projeto --apply` para copiar agentes e skills. Não sobrescreve arquivos divergentes. Os documentos são copiados para `.photino-team/`.
3. No AGENTS.md raiz do consumidor, acrescente: `Para tarefas Photino, leia .photino-team/AGENTS.md e os documentos .photino-team/docs/; caminhos docs/, contracts/ e templates/ das instruções da equipe são relativos a .photino-team/.` Preserve regras existentes. Se desejar, mescle configuração [agents] de `.photino-team/config.example.toml` à configuração Codex existente; não substitua configurações do consumidor.
4. Abra Codex no projeto consumidor e use o prompt de `.photino-team/templates/ACTIVATE.md`, indicando o objetivo. Em instalações que suportam subagentes, peça explicitamente a delegação. O agente principal permanece responsável por integrar e entregar. Em outras instalações, os papéis podem ser executados sequencialmente.
5. Use `docs/TEAM.md`, `docs/STACK.md`, `docs/PROTOCOL.md` e `docs/QUALITY.md` como referência.
## Limites
O pacote define agentes e processos; não cria contas, não executa agentes permanentemente e não inclui um SDK ou MVP Photino compilado. Compatibilidade nativa, versões de dependências, integração com Codex e execução gráfica devem ser homologadas no ambiente real. Licenças de dependências precisam ser auditadas em cada projeto.

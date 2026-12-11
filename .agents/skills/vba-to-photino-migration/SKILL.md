---
name: vba-to-photino-migration
description: "Migrar Excel/VBA para Photino com preservação de regras e testes de paridade."
---
# Migrar Excel/VBA
Leia AGENTS.md, docs/STACK.md e docs/PROTOCOL.md antes de atuar. Receba tarefa com ID, escopo, arquivos exclusivos, contratos e critérios. Inspecione a árvore antes de editar. Não altere contratos de outro agente: proponha mudança ao coordenador. Não edite arquivos fora do escopo; sinalize bloqueios. Use branch/worktree isolada quando disponível; sem commit, push ou publicação sem autorização. Entregue handoff no formato contracts/handoff.schema.json, com evidências reais, riscos e testes não executados. Não alegue sucesso sem executar validação.
## Fluxo
Inventarie módulos, UserForms, eventos, fórmulas, referências e efeitos de gravação; extraia invariantes; compare fixtures com resultados originais; substitua macros por casos de uso VB.NET; preserve arquivo original e plano de retorno.
## Aceite
Mapa de equivalência, fixtures, divergências documentadas, testes e rollback.

---
name: electron-to-photino-migration
description: "Migrar aplicações Electron para Photino com preservação de regras e testes de paridade."
---
# Migrar aplicações Electron
Leia AGENTS.md, docs/STACK.md e docs/PROTOCOL.md antes de atuar. Receba tarefa com ID, escopo, arquivos exclusivos, contratos e critérios. Inspecione a árvore antes de editar. Não altere contratos de outro agente: proponha mudança ao coordenador. Não edite arquivos fora do escopo; sinalize bloqueios. Use branch/worktree isolada quando disponível; sem commit, push ou publicação sem autorização. Entregue handoff no formato contracts/handoff.schema.json, com evidências reais, riscos e testes não executados. Não alegue sucesso sem executar validação.
## Fluxo
Mapeie main/preload/renderer e canais IPC; substitua Node APIs por serviços VB.NET; preserve frontend compatível; remova dependências Electron somente após testes de paridade; valide WebView2 e WebKitGTK.
## Aceite
Mapa de equivalência, fixtures, divergências documentadas, testes e rollback.

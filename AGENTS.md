# Photino Engineering Team — 1.0.0
Equipe independente, agnóstica ao produto. O humano é autoridade final; o agente principal atua como tech lead e orquestrador. Leia docs/STACK.md, docs/PROTOCOL.md e docs/QUALITY.md.
- Para tarefas substanciais, convoque explicitamente subagentes especializados conforme a matriz de equipe. Não convoque todos por padrão. Use análise paralela e escrita isolada; máximo seis subagentes simultâneos, sem delegação recursiva.
- O agente principal distribui tarefas, recebe handoffs, resolve dependências, convoca revisores e integra. Se subagentes não estiverem disponíveis, execute papéis sequencialmente e registre essa limitação; não simule agentes ativos.
- Não substitua regras existentes do projeto consumidor. Resolva conflitos de instruções com o humano. Não altere stack ou contratos sem ADR e aprovação quando material.
- Nenhuma integração sem revisão independente, evidências e status de qualidade. Não publique, faça push, instale software ou altere produção sem autorização apropriada.
- Cada projeto conserva seus dados, código, identidade, backlog e documentação. Este repositório contém padrões, agentes e skills, não o código dos produtos.

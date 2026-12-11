# Photino Engineering Team 1.0.0

> Unidade independente de engenharia de software desktop multiplataforma — VB.NET + Photino.NET.

O **Photino Engineering Team** é um repositório tecnológico reutilizável que reúne 16 agentes especializados, 18 skills, padrões arquiteturais, protocolos de comunicação e critérios de qualidade para desenvolver, modernizar e manter aplicações desktop para Windows e Linux.

A equipe atua em regime de autonomia supervisionada, sob coordenação do agente principal do Codex e autoridade humana. Cada agente possui responsabilidades delimitadas e coopera com os demais por meio de contratos técnicos, tarefas, decisões e evidências de testes.

Este repositório não é uma aplicação final, um SDK ou um serviço autônomo em segundo plano. Ele fornece configurações TOML para agentes Codex, instruções e skills em Markdown e mecanismos de integração com projetos consumidores.

## Sumário

- [Objetivos](#objetivos)
- [Stack tecnológica](#stack-tecnológica)
- [Organização e agentes](#organização-e-agentes)
- [Biblioteca de skills](#biblioteca-de-skills)
- [Comunicação e fluxo de trabalho](#comunicação-e-fluxo-de-trabalho)
- [Qualidade e governança](#qualidade-e-governança)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Instalação e integração](#instalação-e-integração)
- [Ativação no Codex](#ativação-no-codex)
- [Estado da versão e limitações](#estado-da-versão-e-limitações)

## Objetivos

- Padronizar a engenharia de aplicações desktop com VB.NET e Photino.
- Reutilizar competências, práticas e processos em diferentes produtos.
- Coordenar agentes especializados sem sobreposição de responsabilidades.
- Priorizar confiabilidade, segurança, integridade dos dados, usabilidade e manutenção.
- Facilitar a modernização de aplicações Excel/VBA e Electron.
- Desenvolver no Debian 13 e homologar aplicações para Windows e Linux.

A equipe não pertence a um produto específico. Projetos como Gestão de Materiais, AppBipagem, AssistênciaTech, DataAlmoxi e ERP Desktop podem consumir suas capacidades sem compartilhar necessariamente código de negócio, banco de dados, identidade visual ou histórico operacional. Cada projeto conserva seu próprio repositório e suas regras.

## Stack tecnológica

| Categoria | Tecnologia |
| --- | --- |
| Ambiente de desenvolvimento | Debian 13 + Xfce |
| IDE | VS Code |
| Agentes de IA | Codex |
| Linguagem principal | VB.NET |
| Runtime | .NET 10 LTS |
| Desktop Host | Photino.NET |
| Frontend | HTML5, CSS3 e JavaScript |
| Estilização | Tailwind CSS |
| Tabelas | Tabulator |
| Business Intelligence | Apache ECharts |
| Arquitetura | Monólito modular |
| Persistência local | SQLite |
| Persistência central | PostgreSQL (opcional) |
| Acesso aos dados | Dapper |
| Comunicação frontend/backend | JSON / IPC |
| Serialização | System.Text.Json |
| Excel | ClosedXML |
| PDF | PDFsharp + MigraDoc |
| Logs | Serilog |
| Testes | MSTest |
| Versionamento | Git |
| CI/CD | GitHub Actions |
| Distribuição | Windows e Linux |

O Photino utiliza WebViews dos sistemas operacionais, evitando a necessidade de distribuir um Chromium completo junto a cada aplicativo. A compatibilidade das dependências nativas deve ser verificada no ambiente de destino.

A arquitetura separa frontend, host desktop, aplicação, domínio e infraestrutura. A persistência local é independente da rede; sincronização via OneDrive e banco central são recursos opcionais, conforme as necessidades do projeto.

```mermaid
flowchart TD
    F[Frontend HTML CSS JavaScript] -->|JSON / IPC| H[Photino Host]
    H --> A[Application VB.NET]
    A --> D[Domain VB.NET]
    A --> I[Infrastructure VB.NET]
    I --> S[(SQLite local)]
    I -.-> P[(PostgreSQL opcional)]
    I -.-> O[Sincronização OneDrive opcional]
```

Referência: [baseline tecnológica](docs/STACK.md).

## Organização e agentes

```mermaid
flowchart TD
    Human[Diretor de Tecnologia / Supervisão humana] --> TL[Tech Lead Agent]
    TL --> P[Produto]
    TL --> E[Engenharia]
    TL --> D[Dados]
    TL --> C[Confiabilidade]
    TL --> M[Modernização]
    TL --> R[Entrega]
    P --- P1[Product Analyst e UX]
    E --- E1[Host, Backend, Frontend e Spreadsheet UI]
    D --- D1[Data, Sync e Office]
    C --- C1[Reliability, Security e QA]
    M --- M1[Migration]
    R --- R1[Release e Documentation]
```

| Nº | Agente | Responsabilidade |
| --- | --- | --- |
| 01 | Tech Lead Agent | Arquitetura, delegação, dependências, contratos, resolução de conflitos e integração. |
| 02 | Product Analyst Agent | Requisitos, regras de negócio e critérios de aceitação. |
| 03 | Photino Host Engineer | Janela desktop, WebView, ciclo de vida e comunicação JavaScript/VB.NET. |
| 04 | VB.NET Backend Engineer | Entidades, serviços, validações, regras de negócio e operações assíncronas. |
| 05 | Frontend Engineer | HTML, CSS, Tailwind, JavaScript e integração com o backend. |
| 06 | UX/UI Engineer | Usabilidade, acessibilidade e identidade visual corporativa. |
| 07 | Spreadsheet UI Engineer | Grids, filtros, edição, atalhos e interfaces inspiradas no Excel. |
| 08 | Data Engineer | SQLite, Dapper, PostgreSQL, migrations, transações e integridade. |
| 09 | Synchronization Engineer | Filas offline, intercâmbio via OneDrive, sincronização e conflitos. |
| 10 | Office & Reporting Engineer | Excel, PDF, gráficos, indicadores e relatórios. |
| 11 | Reliability Engineer | Prevenção de congelamentos, perdas de registros e problemas de desempenho. |
| 12 | Security Engineer | Segurança do IPC, validação, vulnerabilidades e dependências. |
| 13 | Migration Engineer | Modernização de VBA e Electron preservando regras de negócio. |
| 14 | QA Engineer | Testes funcionais, integrados, regressivos e revisão independente. |
| 15 | Release Engineer | Compilação, empacotamento, dependências, CI/CD e distribuição. |
| 16 | Documentation Engineer | Manuais, decisões arquiteturais, histórico e evidências técnicas. |

Referência: [equipe e responsabilidades](docs/TEAM.md).

## Biblioteca de skills

As skills orientam a execução dos agentes e são mantidas em `.agents/skills/`, cada uma com seu arquivo `SKILL.md`.

| Skill | Especialidade |
| --- | --- |
| `photino-desktop-engineer` | Arquitetura e coordenação |
| `requirements-engineer` | Engenharia de requisitos |
| `photino-host-engineer` | Host e WebView |
| `vbnet-software-engineer` | Engenharia VB.NET |
| `photino-frontend-engineer` | Desenvolvimento frontend |
| `ux-ui-design-engineer` | Interfaces profissionais |
| `spreadsheet-ui-design-engineer` | Interfaces semelhantes ao Excel |
| `sqlite-reliability-engineer` | Integridade dos dados |
| `onedrive-sync-engineer` | Sincronização |
| `office-reporting-engineer` | Excel, PDF e BI |
| `photino-reliability-engineer` | Prevenção de congelamentos |
| `desktop-security-engineer` | Segurança |
| `legacy-migration-engineer` | Modernização |
| `electron-to-photino-migration` | Conversão Electron |
| `vba-to-photino-migration` | Conversão VBA |
| `desktop-qa-engineer` | Testes e homologação |
| `desktop-release-engineer` | DevOps e distribuição |
| `technical-documentation-engineer` | Documentação técnica |

As skills de interface, confiabilidade e migração foram adaptadas à arquitetura Photino; não constituem cópias integrais de skills anteriores.

## Comunicação e fluxo de trabalho

O Tech Lead coordena a troca de informações e encaminha dependências. Cada entrega deve registrar identificação da tarefa, agente responsável, status, arquivos alterados, contratos utilizados, evidências dos testes, riscos, pendências e solicitações a outros agentes. O [contrato JSON de handoff](contracts/handoff.schema.json) padroniza a entrega; consulte também o [protocolo](docs/PROTOCOL.md).

Atividades independentes podem ocorrer em paralelo quando o ambiente Codex permitir. Atividades dependentes aguardam contratos acordados. Nenhum agente deve alterar unilateralmente o escopo de outro; o coordenador resolve conflitos e consolida resultados.

| Etapa | Responsáveis |
| --- | --- |
| 1. Recebimento e requisitos | Tech Lead + Product Analyst |
| 2. Planejamento e arquitetura | Tech Lead + especialistas |
| 3. Contratos técnicos | Backend + Frontend + Data + Host |
| 4. Implementação modular | Agentes especializados |
| 5. Integração | Tech Lead |
| 6. Auditoria e testes independentes | QA + Security + Reliability |
| 7. Correção de não conformidades | Agentes responsáveis |
| 8. Homologação | QA + supervisão humana |
| 9. Documentação e distribuição | Documentation + Release |

### Exemplo de colaboração

Para importar uma planilha, o Frontend solicita uma operação ao Tech Lead, que coordena Host, Backend, Office e Security. O Backend propõe o comando `import.xlsx` com validação prévia e retorno estruturado; Security define restrições de arquivo e autorização; QA verifica arquivos válidos, inválidos, duplicados, cancelamento e falhas. Trata-se de um exemplo de fluxo, não de uma execução real nem de uma API já implementada.

## Qualidade e governança

### Quality Gates

| Gate | Verificação |
| --- | --- |
| G0 | Requisitos, arquitetura e decisões rastreáveis. |
| G1 | Compilação e testes de código e contratos. |
| G2 | Integridade, transações, recuperação e conflitos de dados. |
| G3 | Usabilidade, acessibilidade e desempenho. |
| G4 | Segurança, dependências e vulnerabilidades. |
| G5 | Homologação real em Windows e Debian. |
| G6 | Empacotamento, documentação e evidências de release. |

Falhas críticas bloqueiam a aprovação para produção. Testes não executados não são considerados aprovados. Consulte [os critérios detalhados](docs/QUALITY.md).

### Autoridade e autonomia

| Decisão | Autoridade |
| --- | --- |
| Organização de tarefas | Tech Lead |
| Implementação | Agente responsável |
| Revisão | Agentes revisores |
| Aprovação técnica | Tech Lead + QA |
| Bloqueio por vulnerabilidade | Security Engineer |
| Mudanças significativas de arquitetura | Supervisão humana |
| Alteração de regras de negócio | Supervisão humana |
| Publicação em produção | Supervisão humana |
| Evolução da stack | Supervisão humana + Tech Lead |

## Estrutura do repositório

```text
photino-engineering-team/
├── AGENTS.md
├── README.md
├── CHANGELOG.md
├── .gitignore
├── .codex/
│   ├── config.toml
│   └── agents/                 # 16 configurações TOML
├── .agents/
│   └── skills/                 # 18 skills Markdown
├── contracts/
│   └── handoff.schema.json
├── docs/
│   ├── STACK.md
│   ├── TEAM.md
│   ├── PROTOCOL.md
│   └── QUALITY.md
├── templates/
│   ├── ACTIVATE.md
│   ├── ADR.md
│   └── task.md
└── scripts/
    └── integrate.py
```

## Instalação e integração

### 1. Preparar a equipe

Pré-requisitos para integração: Python 3, diretório consumidor existente e Codex para utilização dos agentes. Git é opcional para a instalação, mas recomendado para versionamento. O SDK .NET e as dependências gráficas serão necessários para desenvolver e executar os projetos consumidores, não para copiar as configurações da equipe.

Extraia o pacote em um diretório independente:

```bash
unzip photino-engineering-team-1.0.0.zip
cd photino-engineering-team
```

Caso o diretório ainda não esteja versionado:

```bash
git init
git add .
git commit -m "Photino Engineering Team 1.0.0"
```

### 2. Integrar a um projeto consumidor

Primeiro, visualize as alterações sem gravar arquivos:

```bash
python3 scripts/integrate.py ~/Projetos/GestaoMateriais
```

Em seguida, aplique:

```bash
python3 scripts/integrate.py ~/Projetos/GestaoMateriais --apply
```

Substitua o caminho pelo diretório existente do seu projeto. O script copia agentes para `.codex/agents/`, skills para `.agents/skills/` e documentos, contratos, templates e instruções para `.photino-team/`. Em caso de arquivos divergentes detectados, interrompe a integração antes da cópia; não sobrescreve esses arquivos. O `AGENTS.md` e a configuração Codex existentes na raiz do consumidor são preservados.

### 3. Configurar o projeto consumidor

Acrescente ao `AGENTS.md` da raiz, preservando as instruções existentes:

```markdown
Para tarefas Photino, leia .photino-team/AGENTS.md e os documentos .photino-team/docs/;
caminhos docs/, contracts/ e templates/ das instruções da equipe são relativos a .photino-team/.
```

Se necessário, crie o `AGENTS.md` do consumidor. Opcionalmente, mescle a seção `[agents]` de `.photino-team/config.example.toml` com a configuração Codex existente, sem substituir configurações do projeto. Revise conflitos manualmente antes de prosseguir.

## Ativação no Codex

Abra o Codex no diretório do projeto consumidor e utilize o prompt de `.photino-team/templates/ACTIVATE.md`, informando o objetivo do trabalho. Solicite explicitamente a delegação a subagentes quando disponível. O agente principal permanece responsável pela integração e pela entrega.

Exemplo de prompt:

```text
Atue como Tech Lead e coordenador da Photino Engineering Team 1.0.0.
Leia .photino-team/AGENTS.md, a baseline, os protocolos, os Quality Gates,
as configurações de agentes e as skills aplicáveis.
Analise os requisitos, a arquitetura, as dependências e as regras de negócio.
Planeje o trabalho, distribua tarefas e defina escopos, contratos e critérios de aceitação.
Delegue atividades independentes em paralelo quando houver suporte a subagentes.
Coordene dependências e integre as entregas, evitando conflitos de implementação.
Exija evidências de testes e revisão independente de QA, Security e Reliability.
Corrija não conformidades e documente decisões, riscos e pendências.
Preserve a identidade e as regras de negócio do consumidor.
Não altere a baseline sem justificativa documentada e aprovação humana.
Se não houver suporte a subagentes, execute os papéis sequencialmente e informe a limitação.

Projeto ou atividade: [descreva o objetivo aqui]
```

## Estado da versão e limitações

### Conteúdo entregue na versão 1.0.0

- [x] 16 configurações de agentes e 18 skills especializadas.
- [x] Baseline tecnológica independente e modelo de governança.
- [x] Protocolo de comunicação e contrato JSON de handoff.
- [x] Sete Quality Gates e templates de tarefas, ativação e decisões arquiteturais.
- [x] Script de integração e documentação de utilização.

### Homologação pendente

- [ ] Compatibilidade nativa e execução gráfica do Photino no Debian 13 e Windows.
- [ ] Execução integrada dos subagentes no ambiente Codex de destino.
- [ ] Validação das versões de dependências e teste com um projeto piloto.
- [ ] Publicação em repositório remoto.

O pacote não cria contas, não executa agentes permanentemente e não inclui SDK, MVP compilado nem serviço de orquestração autônomo. A disponibilidade de subagentes depende da instalação do Codex; a execução sequencial é a alternativa prevista. A compatibilidade de WebViews e bibliotecas nativas, as versões dos pacotes e a distribuição devem ser homologadas no ambiente real. As licenças das dependências devem ser auditadas em cada projeto consumidor; nenhuma licença para este repositório é presumida por este README.

Consulte [AGENTS.md](AGENTS.md) para instruções operacionais e [CHANGELOG.md](CHANGELOG.md) para o histórico de versões.

---

**Photino Engineering Team — uma equipe compartilhada, produtos independentes, engenharia coordenada e supervisão humana.**

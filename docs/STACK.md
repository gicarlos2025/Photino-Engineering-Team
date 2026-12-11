# Baseline tecnológica 1.0.0
Debian 13 + Xfce, VS Code, Codex, Git; .NET 10 LTS, VB.NET com Option Strict/Explicit/Infer On; Photino.NET atrás de IDesktopHost; HTML5/CSS/JS modular, Tailwind CSS compilado, Tabulator, Apache ECharts, assets locais. SQLite via Microsoft.Data.Sqlite + Dapper; PostgreSQL/Npgsql opcional; ClosedXML; PDFsharp/MigraDoc; System.Text.Json; Serilog; Microsoft.Extensions.DependencyInjection/Hosting/Configuration; MSTest, testes JS e GitHub Actions. Distribuição portátil self-contained win-x64 e linux-x64; scripts sh e bat. Node pode ser ferramenta de build frontend, não dependência de execução. Sem servidor HTTP obrigatório.
## Camadas
Desktop.Host (Photino e bridge) -> Application -> Domain; Infrastructure implementa interfaces de Application/Domain. Frontend não acessa SQL, disco ou credenciais diretamente. Domain independente de UI e infraestrutura. Shared restrito a contratos e utilitários estáveis. Cada camada em projeto próprio quando justificável.
## Compatibilidade obrigatória
Photino.NET usa WebView2 no Windows e WebKitGTK no Linux. Documentação nativa histórica cita 4.0; Debian 13 exige validar ABI disponível, dependências com ldd e smoke gráfico real. Não criar symlink falso entre ABIs. PhotinoX (fork com 4.1) é contingência mediante ADR, revisão de licença/proveniência e teste, nunca troca silenciosa. Self-contained não embute necessariamente WebView2 ou bibliotecas GTK. Fixar versões NuGet/npm após restore e smoke, manter lockfiles e registrar licenças. Validar política corporativa sem administrador e execução offline.
## Dados
SQLite exclusivamente local, transações curtas e backup via API consistente; dados em diretório do usuário, não junto ao binário. OneDrive opcional apenas para arquivos de intercâmbio imutáveis; não é banco transacional, lock distribuído ou garantia de sincronização imediata. Se exclusividade forte for requisito, servidor transacional/autoritativo obrigatório. PostgreSQL opcional com controle de acesso, TLS e migrations.
## Fontes
- https://docs.tryphotino.io/Photino-.NET
- https://docs.tryphotino.io/Photino-Native
- https://github.com/tryphotino/photino.NET
- https://github.com/Zeon8/PhotinoX
- https://learn.chatgpt.com/docs/agent-configuration/subagents

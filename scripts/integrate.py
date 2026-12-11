#!/usr/bin/env python3
"""Integra a equipe em projeto consumidor sem sobrescrever arquivos existentes."""
from pathlib import Path
import argparse, shutil, sys
p=argparse.ArgumentParser(); p.add_argument('target'); p.add_argument('--apply',action='store_true'); a=p.parse_args()
src=Path(__file__).resolve().parents[1]; dst=Path(a.target).resolve()
if dst==src or not dst.is_dir(): sys.exit('Escolha um diretório de projeto existente, diferente da equipe.')
files={}
for folder in ['.codex/agents','.agents/skills','docs','contracts','templates']:
 for f in (src/folder).rglob('*'):
  if f.is_file():
   rel=f.relative_to(src); dest=rel if folder.startswith('.') else Path('.photino-team')/rel
   files[dest]=f
files[Path('.photino-team/AGENTS.md')]=src/'AGENTS.md'
files[Path('.photino-team/README.md')]=src/'README.md'
# Preserve AGENTS/config do consumidor: instruções de merge são explícitas.
files[Path('.photino-team/config.example.toml')]=src/'.codex/config.toml'
conflicts=[str(k) for k,v in files.items() if (dst/k).exists() and (not (dst/k).is_file() or (dst/k).read_bytes()!=v.read_bytes())]
if conflicts: sys.exit('Conflitos; nenhuma escrita: '+', '.join(conflicts))
for k,v in files.items():
 print(('COPY' if a.apply else 'PLAN'),k)
 if a.apply:
  target=dst/k; target.parent.mkdir(parents=True,exist_ok=True)
  if not target.exists(): shutil.copy2(v,target)
print('Inclua manualmente no AGENTS.md raiz a instrução de ler .photino-team/AGENTS.md e seus docs. Mescle [agents] da config de exemplo se desejado. Ajuste referências docs/ para .photino-team/docs/ ao executar no consumidor.')

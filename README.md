# Presente CALENDARIO · O Montador da Semana · @ocarlosveiga

**Prompt responde. Agente trabalha.**

Este é o seu presente: o agente **calendario** para o Claude Code. Ele monta a agenda econômica da semana ou do dia em horário de Brasília, com anterior, expectativa, resultado e surpresa, e lista os eventos de alto impacto e os pares mais expostos.

Comando: `/calendario`.

## O que você precisa
- Computador Windows ou Mac.
- **Claude Code instalado** e uma conta paga do Claude (Pro ou superior), ou Claude Console com créditos.
- Internet.

## Como instalar e rodar em 3 passos
1. **Descompacte o zip.** Você vai ver a pasta `presente-calendario`, com este `README.md` e a pasta oculta `.claude`. No Windows, para ver a `.claude`, marque **Exibir > Mostrar > Itens ocultos** no Explorador de Arquivos. No Mac, aperte **Cmd + Shift + .** no Finder.
2. **Abra o terminal dentro da pasta `presente-calendario`** (no Windows 11: botão direito num espaço vazio da pasta > **Abrir no Terminal**) e digite:
   ```
   claude
   ```
   Se pedir login, entre na sua conta. Se aparecer "Not logged in", digite `/login`.
3. **Rode o agente:**
   ```
   /calendario semana
   ```
   Para ver o exemplo pronto, com dados de amostra:
   ```
   /calendario hoje
   ```
   Quando ele pedir permissão para buscar na internet, rodar scripts ou criar arquivos, libere.

Outro jeito de rodar: `/calendario exemplo`.

O agente mostra o relatório no terminal e salva em `relatorios/` em Markdown e HTML. Abra o `.html` com dois cliques para ver no navegador. Os números mudam com o mercado e com a data. Quando um dado não é encontrado, o agente escreve `não encontrado` e não inventa.

A instalação do Claude Code está explicada em `INSTALACAO.md`.

O time completo tem 12 agentes de Forex e macro.

> Conteúdo educacional. Não é recomendação individual de investimento.

**Carlos Veiga · @ocarlosveiga · Prompt responde. Agente trabalha.**

## Licença

MIT. Veja LICENSE.

## Rodar sem conversar

O script lê o calendário público da semana e converte os horários para Brasília.

Windows:

    python scripts\calendario.py semana

Mac:

    python3 scripts/calendario.py semana


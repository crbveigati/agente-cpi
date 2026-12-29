---
name: calendario
description: Calendário Econômico · NFP, CPI, FOMC em horário de Brasília, com anterior, expectativa, resultado e surpresa. Use quando pedirem /calendario ou essa leitura.
argument-hint: "[semana | hoje | exemplo]"
---

# /calendario

Carlos Veiga · @ocarlosveiga · Prompt responde. Agente trabalha.

Entrada recebida: $ARGUMENTS

Execute o agente **calendario** do time Forex (presente CALENDARIO).

1. Se a entrada for `exemplo`, mostre `exemplos/calendario-exemplo.md` e pare.
2. Delegue ao subagente `calendario` (ferramenta de subagente/Task), passando a entrada recebida exatamente como veio. Se não puder delegar, leia `.claude/agents/calendario.md` e siga você mesmo as instruções dele.
3. Garanta as regras do `CLAUDE.md`: todo número com fonte e horário de Brasília, `não encontrado` quando faltar dado, nunca chutar cotação, relatório salvo em `relatorios/` em Markdown e HTML.
4. Mostre o resultado do agente no chat, terminando com "O que observar a seguir" em 3 perguntas, a linha **Conteúdo educacional. Não é recomendação individual de investimento.** e a assinatura **Carlos Veiga · @ocarlosveiga · Prompt responde. Agente trabalha.**

Exemplo para testar: `/calendario exemplo`

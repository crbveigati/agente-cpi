#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Calendário econômico da semana em horário de Brasília.

Carlos Veiga · @ocarlosveiga · Prompt responde. Agente trabalha.
Fonte pública: calendário semanal do Forex Factory (faireconomy.media).
Se a fonte falhar, o relatório diz isso e não inventa evento.
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parents[1]
BRT = ZoneInfo("America/Sao_Paulo")
DISCLAIMER = "Conteúdo educacional. Não é recomendação individual de investimento."
URLS = [
    "https://nfs.faireconomy.media/ff_calendar_thisweek.json",
    "https://cdn-nfs.faireconomy.media/ff_calendar_thisweek.json",
]
MOEDAS = {"USD", "EUR", "GBP", "JPY"}
PARES = {
    "USD": "EURUSD, USDJPY, GBPUSD, XAUUSD",
    "EUR": "EURUSD, EURJPY, EURGBP",
    "GBP": "GBPUSD, GBPJPY, EURGBP",
    "JPY": "USDJPY, EURJPY, GBPJPY",
}
ALTO = ("fomc", "cpi", "non-farm", "nonfarm", "payroll", "gdp", "pib", "pce", "interest rate", "official bank rate")


def buscar():
    ultimo = None
    for url in URLS:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r), url
        except Exception as e:
            ultimo = e
    raise SystemExit(f"Não foi possível ler o calendário público: {ultimo}")


def impacto(ev):
    bruto = (ev.get("impact") or "").strip()
    titulo = (ev.get("title") or "").lower()
    if bruto == "High" or any(k in titulo for k in ALTO):
        return "alto"
    if bruto == "Medium":
        return "médio"
    if bruto == "Holiday":
        return "feriado"
    return "baixo"


def campo(ev, chave):
    v = (ev.get(chave) or "").strip()
    return v if v else "não encontrado"


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else "semana"
    dados, fonte = buscar()
    agora = datetime.now(BRT)
    linhas = []
    for ev in dados:
        moeda = (ev.get("country") or "").upper()
        if moeda not in MOEDAS:
            continue
        dt = datetime.fromisoformat(ev["date"]).astimezone(BRT)
        if modo == "hoje" and dt.date() != agora.date():
            continue
        linhas.append((dt, moeda, ev))
    linhas.sort(key=lambda x: x[0])

    out = []
    out.append("CALENDÁRIO ECONÔMICO · /calendario " + modo)
    out.append(f"Gerado em {agora.strftime('%d/%m/%Y %H:%M')} (horário de Brasília)")
    out.append(f"Fonte: calendário público da semana (Forex Factory) · {fonte}")
    out.append("")
    out.append("Dia        Hora   Moeda  Impacto  Evento")
    altos = []
    expostos = set()
    if not linhas:
        out.append("não encontrado")
    for dt, moeda, ev in linhas:
        imp = impacto(ev)
        titulo = ev.get("title") or "não encontrado"
        out.append(f"{dt.strftime('%d/%m/%Y')}  {dt.strftime('%H:%M')}  {moeda:<5}  {imp:<7}  {titulo}")
        out.append(f"           anterior: {campo(ev,'previous')} · expectativa: {campo(ev,'forecast')} · resultado: {campo(ev,'actual')}")
        prev, fc, act = campo(ev, "previous"), campo(ev, "forecast"), campo(ev, "actual")
        if act != "não encontrado" and fc != "não encontrado":
            out.append(f"           surpresa: resultado {act} · expectativa {fc}")
        if imp == "alto":
            altos.append(f"{dt.strftime('%d/%m %H:%M')} · {moeda} · {titulo}")
            expostos.update(PARES[moeda].split(", "))
    out.append("")
    out.append("EVENTOS DE ALTO IMPACTO")
    if altos:
        for a in altos:
            out.append("• " + a)
    else:
        out.append("• nenhum evento de alto impacto nesta lista")
    out.append("")
    out.append("PARES MAIS EXPOSTOS")
    out.append("• " + (", ".join(sorted(expostos)) if expostos else "não encontrado"))
    out.append("")
    out.append("Quando um campo não vem na fonte, aparece como não encontrado.")
    out.append("Perto de evento de alto impacto, o mercado pode ficar mais volátil.")
    out.append("")
    out.append("Prompt responde. Agente trabalha.")
    out.append(DISCLAIMER)
    texto = "\n".join(out) + "\n"
    destino = RAIZ / "relatorios" / f"calendario-{agora.strftime('%Y%m%d-%H%M')}.md"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(texto, encoding="utf-8")
    print(texto, end="")
    print(f"Salvo em: {destino}")


if __name__ == "__main__":
    main()

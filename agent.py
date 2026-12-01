import requests
import time
from dataclasses import dataclass, field
from typing import List

from config import OPENAI_API_KEY, API_URL
from models import RespostaChatCompletion
from tools import FERRAMENTAS_AGENTE, SYSTEM_PROMPT_AGENTE, executar_tool_call


@dataclass
class Metricas:
    rodadas: int = 0
    tool_calls: int = 0
    ferramentas_usadas: List[str] = field(default_factory=list)
    tokens_totais: int = 0
    segundos: float = 0.0


def chamar_llm_com_ferramentas(mensagens: list) -> RespostaChatCompletion:
    resposta = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"},
        json={"model": "gpt-4o-mini", "messages": mensagens, "tools": FERRAMENTAS_AGENTE},
        timeout=30,
    )
    resposta.raise_for_status()
    return RespostaChatCompletion(**resposta.json())


def executar_agente(pergunta_usuario: str, max_rodadas: int = 4) -> str:
    historico = [
        {"role": "system", "content": SYSTEM_PROMPT_AGENTE},
        {"role": "user", "content": pergunta_usuario},
    ]
    for _ in range(max_rodadas):
        chat = chamar_llm_com_ferramentas(historico)
        if chat.finish_reason == "stop":
            return chat.mensagem.content
        msg = chat.mensagem
        historico.append(msg.model_dump(exclude_none=True))
        for tc in msg.tool_calls:
            historico.append({
                "role": "tool", "tool_call_id": tc.id,
                "content": executar_tool_call(tc.model_dump()),
            })
    return "Não foi possível concluir a resposta dentro do limite de rodadas."


def executar_agente_com_metricas(pergunta_usuario: str, max_rodadas: int = 4):
    m = Metricas()
    inicio = time.time()
    historico = [
        {"role": "system", "content": SYSTEM_PROMPT_AGENTE},
        {"role": "user", "content": pergunta_usuario},
    ]

    for _ in range(max_rodadas):
        m.rodadas += 1
        chat = chamar_llm_com_ferramentas(historico)
        m.tokens_totais += chat.usage.total_tokens

        if chat.finish_reason == "stop":
            m.segundos = time.time() - inicio
            return chat.mensagem.content, m

        msg = chat.mensagem
        historico.append(msg.model_dump(exclude_none=True))
        m.tool_calls += len(msg.tool_calls)
        for tc in msg.tool_calls:
            m.ferramentas_usadas.append(tc.function.name)
            resultado_json = executar_tool_call(tc.model_dump())
            historico.append({
                "role": "tool", "tool_call_id": tc.id, "content": resultado_json,
            })

    m.segundos = time.time() - inicio
    return "Limite de rodadas atingido.", m

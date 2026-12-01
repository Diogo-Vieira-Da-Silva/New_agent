import json
from pydantic import ValidationError

from config import FINNHUB_TOKEN
from models import ParametrosConsultaCambio, ParametrosConsultaAcao
from services import buscar_cambio, buscar_acao


def construir_ferramenta(nome, descricao, schema_cls) -> dict:
    schema = schema_cls.model_json_schema()
    schema.pop("title", None)
    return {"type": "function", "function": {"name": nome, "description": descricao, "parameters": schema}}


SYSTEM_PROMPT_AGENTE = (
    "Você é o agente financeiro corporativo de câmbio, criptomoedas e ações. "
    "Use as ferramentas disponíveis sempre que precisar de dados de mercado em "
    "tempo real, nunca invente valores ou fale de algum assunto que não seja de mercado."
)

FERRAMENTAS_AGENTE = [
    construir_ferramenta("consultar_cambio", "Cotação de câmbio/cripto via AwesomeAPI.", ParametrosConsultaCambio),
    construir_ferramenta("consultar_acao", "Cotação de ação via Finnhub.", ParametrosConsultaAcao),
]


def executar_consultar_cambio(pares: list) -> dict:
    painel = buscar_cambio(pares)
    return {c: v.model_dump() for c, v in painel.items()} if painel else {"erro": "AwesomeAPI indisponível."}


def executar_consultar_acao(ticker: str) -> dict:
    acao = buscar_acao(ticker, FINNHUB_TOKEN)
    return acao.model_dump() if acao else {"erro": f"Ticker {ticker} não encontrado."}


ROTEADOR = {
    "consultar_cambio": (executar_consultar_cambio, ParametrosConsultaCambio),
    "consultar_acao": (executar_consultar_acao, ParametrosConsultaAcao),
}


def executar_tool_call(tool_call: dict) -> str:
    nome = tool_call["function"]["name"]
    if nome not in ROTEADOR:
        return json.dumps({"erro": f"Ferramenta desconhecida: {nome}"}, ensure_ascii=False)
    funcao, schema_cls = ROTEADOR[nome]
    try:
        args = schema_cls(**json.loads(tool_call["function"]["arguments"])).model_dump()
        return json.dumps(funcao(**args), ensure_ascii=False)
    except (json.JSONDecodeError, ValidationError) as erro:
        return json.dumps({"erro": str(erro)}, ensure_ascii=False)

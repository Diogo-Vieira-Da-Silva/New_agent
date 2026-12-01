import requests
from typing import Dict, Optional

from models import CotacaoMoeda, CotacaoAcao


def buscar_cambio(pares: list) -> Dict[str, "CotacaoMoeda"]:
    url = f"https://economia.awesomeapi.com.br/json/last/{','.join(pares)}"
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    return {c: CotacaoMoeda(**d) for c, d in resposta.json().items()}


def buscar_acao(ticker: str, token: str) -> Optional["CotacaoAcao"]:
    resposta = requests.get(
        "https://finnhub.io/api/v1/quote",
        params={"symbol": ticker, "token": token}, timeout=10,
    )
    resposta.raise_for_status()
    try:
        return CotacaoAcao(ticker=ticker, **resposta.json())
    except Exception:
        return None

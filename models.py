from pydantic import BaseModel, Field, field_validator
from typing import List, Optional


class CotacaoMoeda(BaseModel):
    code: str
    codein: Optional[str] = None
    name: Optional[str] = None
    high: Optional[str] = None
    low: Optional[str] = None
    varBid: Optional[str] = None
    pctChange: Optional[str] = None
    bid: Optional[str] = None
    ask: Optional[str] = None
    timestamp: Optional[str] = None
    create_date: Optional[str] = None


class CotacaoAcao(BaseModel):
    ticker: str
    c: Optional[float] = None
    h: Optional[float] = None
    l: Optional[float] = None
    o: Optional[float] = None
    pc: Optional[float] = None
    t: Optional[int] = None


class ToolCallFuncao(BaseModel):
    name: str
    arguments: str


class ToolCall(BaseModel):
    id: str
    type: str
    function: ToolCallFuncao


class MensagemResposta(BaseModel):
    role: str
    content: Optional[str] = None
    tool_calls: Optional[List[ToolCall]] = None


class UsoTokens(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class Escolha(BaseModel):
    index: int
    message: MensagemResposta
    finish_reason: str


class RespostaChatCompletion(BaseModel):
    id: str
    model: str
    choices: List[Escolha]
    usage: UsoTokens

    @property
    def mensagem(self) -> MensagemResposta:
        return self.choices[0].message

    @property
    def finish_reason(self) -> str:
        return self.choices[0].finish_reason


class ParametrosConsultaCambio(BaseModel):
    pares: List[str] = Field(..., min_length=1)

    @field_validator("pares")
    @classmethod
    def normalizar_pares(cls, v):
        return [p.upper().strip() for p in v]


class ParametrosConsultaAcao(BaseModel):
    ticker: str = Field(..., min_length=1, max_length=6)

    @field_validator("ticker")
    @classmethod
    def normalizar_ticker(cls, v):
        return v.upper().strip()

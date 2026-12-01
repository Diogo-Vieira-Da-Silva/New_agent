# Financial Market Assistant

### Overview

This project is a command-line financial assistant written in Python. It sends a
user's question to OpenAI's Chat Completions API and can call tools to retrieve
currency/cryptocurrency quotes from AwesomeAPI or US stock quotes from Finnhub.
The assistant can then use the returned data to compose its answer.

The application uses Pydantic models to validate API responses and tool
arguments. Its agent supports multiple tool-calling rounds and can optionally
collect execution metrics.

### Files

- `config.py` reads `OPENAI_API_KEY` and `FINNHUB_TOKEN` from environment
  variables and defines the OpenAI API URL. It does not load a `.env` file.
- `models.py` defines Pydantic models for currency quotes, stock quotes,
  OpenAI responses, token usage, and tool arguments. It also normalizes currency
  pairs and stock tickers.
- `services.py` contains the HTTP requests to AwesomeAPI and Finnhub and
  converts their responses into quote models.
- `tools.py` builds the tool schemas sent to OpenAI, routes tool calls to the
  quote services, validates their arguments, and serializes their results.
- `agent.py` sends the conversation to OpenAI, processes tool calls, and
  provides `executar_agente` and `executar_agente_com_metricas`. The metrics
  include rounds, tool calls, tool names, token count, and elapsed time.
- `main.py` is the primary entry point. It runs the sample questions, including
  currency, stock, general conversation, conversion, and metrics examples.
- `exemplo.py` is a smaller alternative entry point that runs two sample
  questions by calling the agent from `main.py`.

### Requirements

- Python 3.9 or later.
- The `requests` and `pydantic` packages. This code uses Pydantic 2 features.
- An OpenAI API key and a Finnhub token. The OpenAI key is needed for the
  assistant; the Finnhub token is needed for stock quote requests.

Install the packages from PowerShell:

```powershell
python -m pip install requests "pydantic>=2"
```

### Configure and run

Set the keys in the same PowerShell window where you will run the program.
Replace the example values with your own keys; do not paste real keys into
source code or share them.

```powershell
$env:OPENAI_API_KEY = "your-openai-key"
$env:FINNHUB_TOKEN = "your-finnhub-token"
python main.py
```

To run the smaller example instead:

```powershell
python exemplo.py
```

The current `config.py` reads operating-system environment variables directly;
it does not automatically read a `.env` file. Setting variables in PowerShell
as shown above applies to that terminal session. The sample `main.py` makes
multiple API requests, which may incur provider charges or usage.

---

----------------------------------------------------------------TRADUÇÃO------------------------------------------

### Visão geral

Este projeto é um assistente financeiro de linha de comando escrito em Python.
Ele envia a pergunta do usuário para a API Chat Completions da OpenAI e pode
chamar ferramentas para consultar cotações de moedas/criptomoedas na AwesomeAPI
ou de ações dos Estados Unidos na Finnhub. Em seguida, o assistente pode usar
os dados retornados para elaborar a resposta.

A aplicação usa modelos Pydantic para validar respostas das APIs e argumentos
das ferramentas. O agente permite várias rodadas de chamadas de ferramentas e
também pode coletar métricas de execução.

### Arquivos

- `config.py` lê `OPENAI_API_KEY` e `FINNHUB_TOKEN` das variáveis de ambiente e
  define a URL da API da OpenAI. Ele não carrega um arquivo `.env`.
- `models.py` define modelos Pydantic para cotações de moedas e ações, respostas
  da OpenAI, uso de tokens e argumentos das ferramentas. Também normaliza pares
  de moedas e tickers.
- `services.py` contém as requisições HTTP à AwesomeAPI e à Finnhub e converte
  as respostas em modelos de cotação.
- `tools.py` monta os esquemas de ferramentas enviados à OpenAI, direciona as
  chamadas aos serviços de cotação, valida argumentos e serializa resultados.
- `agent.py` envia a conversa à OpenAI, processa chamadas de ferramentas e
  fornece `executar_agente` e `executar_agente_com_metricas`. As métricas
  incluem rodadas, chamadas e nomes das ferramentas, tokens e tempo decorrido.
- `main.py` é o ponto de entrada principal. Executa perguntas de exemplo sobre
  câmbio, ações, conversa geral, conversão e coleta de métricas.
- `exemplo.py` é uma alternativa mais curta: executa duas perguntas de exemplo
  chamando o agente definido em `main.py`.

### Requisitos

- Python 3.9 ou superior.
- Os pacotes `requests` e `pydantic`. O código usa recursos do Pydantic 2.
- Uma chave de API da OpenAI e um token da Finnhub. A chave da OpenAI é
  necessária para o assistente; o token da Finnhub é necessário para consultar
  cotações de ações.

Instale os pacotes pelo PowerShell:

```powershell
python -m pip install requests "pydantic>=2"
```

### Configuração e execução

Defina as chaves na mesma janela do PowerShell em que executará o programa.
Substitua os valores de exemplo pelas suas chaves; não coloque chaves reais no
código-fonte nem as compartilhe.

```powershell
$env:OPENAI_API_KEY = "sua-chave-openai"
$env:FINNHUB_TOKEN = "seu-token-finnhub"
python main.py
```

Para executar o exemplo menor:

```powershell
python exemplo.py
```

O `config.py` atual lê diretamente as variáveis de ambiente do sistema; ele não
lê automaticamente um arquivo `.env`. As variáveis definidas no PowerShell,
como no exemplo, valem para aquela sessão do terminal. O `main.py` de exemplo
faz várias requisições às APIs, que podem gerar cobranças ou consumo de cota.

---

---------------------------------------------------------TRADUCCÍON-----------------------------------------------

### Descripción general

Este proyecto es un asistente financiero de línea de comandos escrito en
Python. Envía la pregunta del usuario a la API Chat Completions de OpenAI y
puede llamar herramientas para consultar cotizaciones de divisas/
criptomonedas en AwesomeAPI o de acciones estadounidenses en Finnhub. Después,
el asistente puede utilizar los datos obtenidos para redactar su respuesta.

La aplicación utiliza modelos Pydantic para validar las respuestas de las API
y los argumentos de las herramientas. El agente admite varias rondas de
llamadas a herramientas y también puede recopilar métricas de ejecución.

### Archivos

- `config.py` lee `OPENAI_API_KEY` y `FINNHUB_TOKEN` de las variables de entorno
  y define la URL de la API de OpenAI. No carga un archivo `.env`.
- `models.py` define modelos Pydantic para cotizaciones de divisas y acciones,
  respuestas de OpenAI, uso de tokens y argumentos de las herramientas.
  También normaliza pares de divisas y tickers.
- `services.py` contiene las solicitudes HTTP a AwesomeAPI y Finnhub y convierte
  sus respuestas en modelos de cotización.
- `tools.py` construye los esquemas de herramientas enviados a OpenAI, dirige
  las llamadas a los servicios de cotización, valida argumentos y serializa
  los resultados.
- `agent.py` envía la conversación a OpenAI, procesa las llamadas a
  herramientas y ofrece `executar_agente` y
  `executar_agente_com_metricas`. Las métricas incluyen rondas, llamadas y
  nombres de herramientas, tokens y tiempo transcurrido.
- `main.py` es el punto de entrada principal. Ejecuta preguntas de ejemplo
  sobre divisas, acciones, conversación general, conversión y métricas.
- `exemplo.py` es una alternativa más corta que ejecuta dos preguntas de
  ejemplo llamando al agente definido en `main.py`.

### Requisitos

- Python 3.9 o posterior.
- Los paquetes `requests` y `pydantic`. Este código utiliza funciones de
  Pydantic 2.
- Una clave de API de OpenAI y un token de Finnhub. La clave de OpenAI es
  necesaria para el asistente; el token de Finnhub es necesario para consultar
  cotizaciones de acciones.

Instala los paquetes desde PowerShell:

```powershell
python -m pip install requests "pydantic>=2"
```

### Configuración y ejecución

Define las claves en la misma ventana de PowerShell donde ejecutarás el
programa. Sustituye los valores de ejemplo por tus claves; no incluyas claves
reales en el código fuente ni las compartas.

```powershell
$env:OPENAI_API_KEY = "tu-clave-openai"
$env:FINNHUB_TOKEN = "tu-token-finnhub"
python main.py
```

Para ejecutar el ejemplo más pequeño:

```powershell
python exemplo.py
```

El `config.py` actual lee directamente las variables de entorno del sistema; no
lee automáticamente un archivo `.env`. Las variables definidas en PowerShell,
como en el ejemplo, solo están disponibles en esa sesión de terminal. El
`main.py` de ejemplo realiza varias solicitudes a las API, que pueden generar
cargos o consumo de cuota.

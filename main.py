from agent import executar_agente, executar_agente_com_metricas


if __name__ == "__main__":
    print(executar_agente("Como está o euro?"))
    print(executar_agente("E a Apple?"))
    print(executar_agente("Briefing de hoje, por favor."))
    print(executar_agente("Bom dia, como você está?"))
    print(executar_agente("Quanto custa a ação da Tesla, em reais?"))
    print(executar_agente("Qual o preço da ação XPTO999?"))

    resposta, metricas = executar_agente_com_metricas("Briefing de hoje, por favor.")
    print(resposta)
    print(f"Rodadas: {metricas.rodadas} | Tool calls: {metricas.tool_calls} | "
          f"Ferramentas: {metricas.ferramentas_usadas} | "
          f"Tokens: {metricas.tokens_totais} | Tempo: {metricas.segundos:.2f}s")

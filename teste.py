# ARQUIVO: rodar_tudo.py
import asyncio
import robo_core
import time

# ==============================================================================
# DICIONÁRIO OFICIAL DE RELATÓRIOS
# ==============================================================================
LINKS_RELATORIOS = {
    "PICKING_TTS_MULTI": "https://lookerstudio.google.com/reporting/9c31074a-88e5-4cbe-baae-9372d6dae0ad/page/p_960xu7q98c?pli=1&params=%7B%22df61%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580picking%22,%22df69%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25802%25C2%25BA%2520turno%22,%22df71%22:%22exclude%25EE%2580%25803%25EE%2580%2580undefined%22,%22df192%22:%22ORexclude%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580RK-L-P2S%25EE%2580%2580RK-H-P2S%25EE%2580%2580RK-H%25EE%2580%2581include%25EE%2580%25803%25EE%2580%2580NU%25EE%2580%2582%22,%22df56%22:%22exclude%25EE%2580%25803%25EE%2580%2580undefined%22%7D",
    
    "PICKING_NTT_MULTI": "https://lookerstudio.google.com/reporting/9c31074a-88e5-4cbe-baae-9372d6dae0ad/page/p_960xu7q98c?pli=1&params=%7B%22df61%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580picking%22,%22df192%22:%22ORinclude%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580RK-H%25EE%2580%2581include%25EE%2580%25803%25EE%2580%2580NU%25EE%2580%2582%22,%22df69%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25802%25C2%25BA%2520turno%22,%22df56%22:%22include%25EE%2580%25801%25EE%2580%2580IN%25EE%2580%258014%22%7D",
    
    "PACKING_TT_MONO": "https://lookerstudio.google.com/reporting/9c31074a-88e5-4cbe-baae-9372d6dae0ad/page/p_960xu7q98c?pli=1&params=%7B%22df61%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580packing%22,%22df69%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25802%25C2%25BA%2520turno%22,%22df71%22:%22exclude%25EE%2580%25803%25EE%2580%2580undefined%22,%22df66%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580TOT_SINGLE_SKU%25EE%2580%2580N%252FA%22,%22df192%22:%22exclude%25EE%2580%25803%25EE%2580%2580undefined%22%7D",
    
    "PACKING_TT_MULTI": "https://lookerstudio.google.com/reporting/9c31074a-88e5-4cbe-baae-9372d6dae0ad/page/p_960xu7q98c?pli=1&params=%7B%22df61%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580packing%22,%22df66%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580TOT_MULTI_BATCH%25EE%2580%2580N%252FA%22,%22df69%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25802%25C2%25BA%2520turno%22%7D",
    
    "PACKING_NTT": "https://lookerstudio.google.com/reporting/9c31074a-88e5-4cbe-baae-9372d6dae0ad/page/p_960xu7q98c?pli=1&params=%7B%22df61%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580packing%22,%22df66%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580NON_TOT_SINGLE_SKU%25EE%2580%2580N%252FA%22,%22df69%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25802%25C2%25BA%2520turno%22%7D",
    
    "PTW": "https://lookerstudio.google.com/reporting/9c31074a-88e5-4cbe-baae-9372d6dae0ad/page/p_960xu7q98c?pli=1&params=%7B%22df61%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580putwallin%22,%22df66%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580N%252FA%22,%22df69%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25802%25C2%25BA%2520turno%22%7D"
}

async def mestre_loop():
    while True:
        print(f"\n[{time.strftime('%H:%M:%S')}] >>> INICIANDO CICLO DE ATUALIZAÇÃO...")
        
        # Chama o robo_core para processar todos os links acima
        await robo_core.iniciar_robo(LINKS_RELATORIOS)
        
        print(f"\n[{time.strftime('%H:%M:%S')}] >>> CICLO FINALIZADO.")
        print("Aguardando 1 hora para a próxima execução (Não feche esta janela)...")
        
        # Espera 3600 segundos (1 hora)
        await asyncio.sleep(3600)

if __name__ == "__main__":
    try:
        asyncio.run(mestre_loop())
    except KeyboardInterrupt:
        print("\nRobô desligado pelo usuário.")
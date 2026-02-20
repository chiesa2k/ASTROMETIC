import asyncio
from robo_core import iniciar_robo

# Coloque TODOS os relatórios que você quer rodar de uma vez aqui:
TODOS_OS_LINKS = {
    "PICKING_NTT": 'https://lookerstudio.google.com/reporting/9c31074a... (link inteiro do NTT)',
    "PICKING_TTS_MULTI": 'https://lookerstudio.google.com/reporting/9c31074a... (link inteiro do TTS)',
}

if __name__ == "__main__":
    # O robô vai abrir o navegador, rodar o NTT, recortar, chamar o alfaiate, 
    # fechar a aba, abrir outra aba e rodar o TTS automaticamente!
    asyncio.run(iniciar_robo(TODOS_OS_LINKS))
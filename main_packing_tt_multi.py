# ARQUIVO: main_tts_multi.py
import asyncio
from robo_core import iniciar_robo

# Configure aqui o NOME que vai pro arquivo e o LINK
MEUS_LINKS = {
    "PACKING_TT_MULTI": 'https://lookerstudio.google.com/reporting/9c31074a-88e5-4cbe-baae-9372d6dae0ad/page/p_960xu7q98c?pli=1&params=%7B%22df61%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580packing%22,%22df66%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580TOT_MULTI_BATCH%25EE%2580%2580N%252FA%22,%22df69%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25802%25C2%25BA%2520turno%22%7D',
}

if __name__ == "__main__":
    asyncio.run(iniciar_robo(MEUS_LINKS))
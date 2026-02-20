import asyncio
from playwright.async_api import async_playwright
import os
import re
from PIL import Image
import alfaiate

# ==============================================================================
# 1. CONFIGURAÇÃO (Seus Links)
# ==============================================================================
LINKS = {
    "PICKING_NTT":       'https://lookerstudio.google.com/reporting/9c31074a-88e5-4cbe-baae-9372d6dae0ad/page/p_960xu7q98c?pli=1&params=%7B%22df61%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580picking%22,%22df69%22:%22include%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25802%25C2%25BA%2520turno%22,%22df71%22:%22ORexclude%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%25801%25C2%25BA%2520Turno%25EE%2580%2581include%25EE%2580%25803%25EE%2580%2580NU%25EE%2580%2582%22,%22df192%22:%22ORinclude%25EE%2580%25800%25EE%2580%2580IN%25EE%2580%2580RK-L-P2S%25EE%2580%2580RK-H-P2S%25EE%2580%2580RK-H%25EE%2580%2581include%25EE%2580%25803%25EE%2580%2580NU%25EE%2580%2582%22,%22df56%22:%22ORexclude%25EE%2580%25801%25EE%2580%2580IN%25EE%2580%258017%25EE%2580%2581include%25EE%2580%25803%25EE%2580%2580NU%25EE%2580%2582%22%7D',
}

# ==============================================================================
# 2. ÁREA DE RECORTE (CALIBRADA)
# ==============================================================================
# Esquerda (Pula Filtros), Topo (Pula Cabeçalho), Direita (Fim), Baixo (Fim)
AREA_DE_CORTE = (330, 145, 1920, 1080) 

# ==============================================================================
# 3. LÓGICA E INTELIGÊNCIA
# ==============================================================================
async def ler_horario_preciso(page):
    print("   [CÉREBRO] Lendo data...")
    regex = re.compile(r"\d{1,2}\s+de\s+[a-zç]+\.?\s+de\s+\d{4},\s+(\d{2}):(\d{2}):\d{2}", re.IGNORECASE)
    try:
        el = page.get_by_text(regex).first
        await el.wait_for(timeout=5000)
        match = regex.search(await el.inner_text())
        if match: return int(match.group(1)), int(match.group(2))
    except: pass
    print("   [AVISO] Data não encontrada.")
    return None, None

def calcular_horas(hora, minuto):
    print(f"   [CALCULANDO] {hora}:{minuto}")
    if hora < 14: return []
    lista = []
    for h in range(14, hora + 1):
        if h == hora:
            if minuto >= 40: lista.append(str(h))
        else:
            lista.append(str(h))
    return lista

async def aplicar_filtro(page, lista):
    if not lista: return
    print("   [AÇÃO] Aplicando filtros...")
    
    # Abre (Force Click)
    await page.get_by_role("button", name=re.compile("Hora", re.IGNORECASE)).first.click(force=True)
    busca = page.get_by_role("combobox", name="Digite para pesquisar")
    await busca.wait_for()
    
    for i, h in enumerate(lista):
        await busca.click(force=True)
        await busca.fill(h)
        await page.wait_for_timeout(1000)
        
        if i == 0: # Limpeza
            check = page.get_by_role("checkbox", name=re.compile(f"^{h}$"))
            await check.hover()
            await page.wait_for_timeout(200)
            await page.get_by_role("button", name="somente").click(force=True)
        else: # Adição
            await page.get_by_role("checkbox", name=re.compile(f"^{h}$")).click(force=True)
            
        try: await page.get_by_role("button", name="Clear Input").click(force=True)
        except: await busca.fill("")

    # Fecha
    backdrop = page.locator(".popup-backdrop")
    if await backdrop.is_visible(): await backdrop.click(force=True)
    else: await page.mouse.click(600, 50)

# ==============================================================================
# MAIN
# ==============================================================================
async def main():
    user_data_path = os.path.join(os.getcwd(), 'user_data')
    
    async with async_playwright() as p:
        print("--- ROBÔ V42 (DELAY + CORTE PRECISO) ---")
        
        context = await p.chromium.launch_persistent_context(
            user_data_dir=user_data_path,
            headless=False,
            viewport={"width": 1920, "height": 1080}, # FULL HD TRAVADO
            args=["--start-maximized"],
            device_scale_factor=1
        )
        
        for nome_relatorio, link in LINKS.items():
            print(f"\n>>> {nome_relatorio}")
            page = await context.new_page()
            
            try:
                await page.goto(link, wait_until='domcontentloaded')
                print("   -> Carregando inicial (15s)...")
                await page.wait_for_timeout(15000)
                
                # Inteligência
                hora, minuto = await ler_horario_preciso(page)
                if hora:
                    lista = calcular_horas(hora, minuto)
                    await aplicar_filtro(page, lista)
                    
                    # --- NOVO DELAY SOLICITADO ---
                    print("   -> Aguardando 5s para renderização total...")
                    await page.wait_for_timeout(5000)
                    
                    # 1. Print Bruto (Qualidade Máxima)
                    temp = "temp.png"
                    await page.screenshot(path=temp, full_page=False)
                    
                    # 2. Recorte
                    print("   -> Recortando...")
                    with Image.open(temp) as img:
                        corte = img.crop(AREA_DE_CORTE)
                        
                        destino = f"prints_finais/{nome_relatorio}.png"
                        if not os.path.exists('prints_finais'): os.makedirs('prints_finais')
                        
                        # Salva com qualidade máxima
                        corte.save(destino, quality=100, optimize=True)
                        print(f"   -> Salvo: {destino}")

                        # -----------------------------------------------------------
                        # ADIÇÃO: CHAMANDO O ALFAIATE PARA GERAR O RECORTE FINAL
                        # -----------------------------------------------------------
                        print(f"   -> Executando Alfaiate em: {destino}")
                        alfaiate.processar_imagem(destino)
                        # -----------------------------------------------------------
                    
                    try: os.remove(temp)
                    except: pass
                
            except Exception as e:
                print(f"   -> ERRO: {e}")
            
            await page.close()
            
        print("\nPROCESSO CONCLUÍDO.")
        input("Enter para fechar...")
        await context.close()

if __name__ == "__main__":
    asyncio.run(main())
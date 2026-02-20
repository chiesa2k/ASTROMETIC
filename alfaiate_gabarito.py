from PIL import Image, ImageDraw, ImageFont
import os

ARQUIVO_ENTRADA = "print_bruto_hd.png" 

# --- JÁ DEFINIDOS ---
TOPO = 30
BAIXO = 580
ESQUERDA = 255

def desenhar_teste():
    if not os.path.exists(ARQUIVO_ENTRADA):
        print(f"ERRO: Coloque o arquivo '{ARQUIVO_ENTRADA}' na pasta.")
        return

    try:
        img = Image.open(ARQUIVO_ENTRADA)
        draw = ImageDraw.Draw(img)
        
        # 1. DESENHA O QUE JÁ ESTÁ TRAVADO (AZUL)
        # Linha superior, inferior e lateral esquerda
        draw.line([(ESQUERDA, TOPO), (1920, TOPO)], fill="cyan", width=3)
        draw.line([(ESQUERDA, BAIXO), (1920, BAIXO)], fill="cyan", width=3)
        draw.line([(ESQUERDA, TOPO), (ESQUERDA, BAIXO)], fill="cyan", width=5)

        # ---------------------------------------------------------
        # 2. OPÇÕES PARA A DIREITA (ONDE FECHA O CORTE)
        # ---------------------------------------------------------
        
        # Opção A (Roxo): 1920 (Tela inteira - Pode pegar barra de rolagem)
        draw.line([(1915, TOPO), (1915, BAIXO)], fill="purple", width=5) # 1915 pra aparecer
        draw.text((1800, 100), "ROXO (1920)", fill="purple", font_size=40)

        # Opção B (Vermelho): 1900 (Corte clássico de margem)
        draw.line([(1180, TOPO), (1180, BAIXO)], fill="red", width=5)
        draw.text((1780, 150), "VERMELHO (1900)", fill="red", font_size=40)

        # Opção C (Laranja): 1880 (Mais fechado)
        draw.line([(1880, TOPO), (1880, BAIXO)], fill="orange", width=5)
        draw.text((1760, 200), "LARANJA (1880)", fill="orange", font_size=40)
        
        # Opção D (Amarelo): 1850 (Bem justo no último gráfico)
        draw.line([(1850, TOPO), (1850, BAIXO)], fill="yellow", width=5)
        draw.text((1730, 250), "AMARELO (1850)", fill="yellow", font_size=40)

        img.save("teste_direita.png")
        print("\nSUCESSO! Abra 'teste_direita.png'.")
        print("Veja qual linha fecha melhor a imagem sem cortar dados.")
        
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    desenhar_teste()
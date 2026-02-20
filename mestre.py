# ARQUIVO: mestre.py
import subprocess
import sys
import time

def executar_script(nome_script, descricao):
    print(f"\n" + "="*50)
    print(f"[{descricao.upper()}] - Iniciando {nome_script}...")
    print("="*50)
    
    # sys.executable garante que ele use o Python do seu .venv
    resultado = subprocess.run([sys.executable, nome_script])
    
    if resultado.returncode == 0:
        print(f"\n[OK] {descricao} concluída com sucesso!")
        return True
    else:
        print(f"\n[ERRO] Ocorreu uma falha durante a {descricao}.")
        return False

def iniciar_automacao_completa():
    print(">>> INICIANDO SISTEMA DE AUTOMAÇÃO INTEGRADO <<<")
    
    # FASE 1: Extração e Recorte (Looker Studio + Alfaiate)
    # Aqui ele chama o arquivo que você já tem configurado para rodar a fila
    sucesso_extracao = executar_script("rodar_tudo.py", "Fase 1: Geração de Relatórios")
    
    if sucesso_extracao:
        print("\nAguardando 10 segundos antes de iniciar o Mensageiro...")
        time.sleep(10)
        
        # FASE 2: Envio para o WhatsApp
        executar_script("carteiro.py", "Fase 2: Envio pelo WhatsApp")
    else:
        print("\n[ALERTA] A Fase 1 falhou. O envio (Fase 2) foi cancelado para evitar envio de dados incorretos.")

    print("\n" + "="*50)
    print(" AUTOMAÇÃO MESTRE FINALIZADA!")
    print("="*50)
    
    # Pausa final para você conseguir ler o terminal antes de fechar
    input("\nPressione [ENTER] para encerrar a janela do terminal...")

if __name__ == "__main__":
    iniciar_automacao_completa()
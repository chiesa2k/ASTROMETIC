# config.py
from datetime import datetime

# Função auxiliar para decidir os Turnos Head baseada na hora
def obter_turnos_head(hora_atual):
    """
    Regra:
    - Das 8h às 18:59 → T2 e T4
    - Das 19h em diante → T2, T4 e T5
    """
    if hora_atual >= 19:
        return ["T2", "T4", "T5"]
    return ["T2", "T4"]


# Configuração central dos relatórios
def obter_configuracoes(hora_report):
    """
    Gera a configuração de todos os relatórios baseada na hora da última atualização.
    
    Args:
        hora_report (int): Hora da última atualização (0-23)
    
    Returns:
        list: Lista de configurações de relatórios
    
    Relatórios:
        1. PICKING_TTS_MULTI - Picking com áreas RS, HV, BL-P2S, BL
        2. PICKING_NTT - Picking com áreas RK-H, RK-L-P2S, RK-H-P2S
        3. PACKING_TT_MONO - (Aguardando detalhamento)
        4. PACKING_TT_MULTI - (Aguardando detalhamento)
        5. PACKING_NTT - (Aguardando detalhamento)
        6. PTW - (Aguardando detalhamento)
    """
    
    turnos_head = obter_turnos_head(hora_report)
    
    # === ÁREAS DE COLETA ===
    # PICKING TTS MULTI: áreas de coleta padrão
    areas_picking_tts_multi = ["RS", "HV", "BL-P2S", "BL"]
    
    # PICKING NTT: áreas de coleta específicas
    areas_picking_ntt = ["RK-H", "RK-L-P2S", "RK-H-P2S"]
    
    # === PROCESS PATHS COMUNS ===
    process_paths_todos = [
        "TOT_SINGLE_SKU", 
        "TOT_MULTI_BATCH", 
        "NON_TOT_SINGLE_SKU", 
        "NON_TOT_MULTI_ORDER", 
        "NON_TOT_MONO_SIOC", 
        "N/A"
    ]

    return [
        # ============================================================
        # 1. PICKING TTS MULTI
        # ============================================================
        {
            "nome": "PICKING_TTS_MULTI",
            "filtros": {
                "Processo Net": ["Packing"],
                "Turno Trab": ["2º Turno"],
                "Turno Head": turnos_head,
                "Process Path": process_paths_todos,
                "Área de Coleta": areas_picking_tts_multi,
            }
        },
        
        # ============================================================
        # 2. PICKING NTT
        # Mesma config do TTS MULTI, apenas muda Área de Coleta
        # ============================================================
        {
            "nome": "PICKING_NTT",
            "filtros": {
                "Processo Net": ["Packing"],
                "Turno Trab": ["2º Turno"],
                "Turno Head": turnos_head,
                "Process Path": process_paths_todos,
                "Área de Coleta": areas_picking_ntt,
            }
        },
        
        # ============================================================
        # 3. PACKING TT MONO
        # TODO: Aguardando detalhamento do usuário
        # ============================================================
        {
            "nome": "PACKING_TT_MONO",
            "filtros": {
                "Processo Net": ["Packing"],
                "Turno Trab": ["2º Turno"],
                "Turno Head": turnos_head,
                "Process Path": ["TOT_SINGLE_SKU", "N/A"],  # Placeholder
            }
        },
        
        # ============================================================
        # 4. PACKING TT MULTI
        # TODO: Aguardando detalhamento do usuário
        # ============================================================
        {
            "nome": "PACKING_TT_MULTI",
            "filtros": {
                "Processo Net": ["Packing"],
                "Turno Trab": ["2º Turno"],
                "Turno Head": turnos_head,
                "Process Path": ["TOT_MULTI_BATCH", "N/A"],  # Placeholder
            }
        },
        
        # ============================================================
        # 5. PACKING NTT
        # TODO: Aguardando detalhamento do usuário
        # ============================================================
        {
            "nome": "PACKING_NTT",
            "filtros": {
                "Processo Net": ["Packing"],
                "Turno Trab": ["2º Turno"],
                "Turno Head": turnos_head,
                "Process Path": ["NON_TOT_SINGLE_SKU", "N/A"],  # Placeholder
            }
        },
        
        # ============================================================
        # 6. PTW (Put to Wall)
        # TODO: Aguardando detalhamento do usuário
        # ============================================================
        {
            "nome": "PTW",
            "filtros": {
                "Processo Net": ["putwallin"],
                "Turno Trab": ["2º Turno"],
                "Turno Head": turnos_head,
                "Process Path": ["N/A"],  # Placeholder
            }
        }
    ]
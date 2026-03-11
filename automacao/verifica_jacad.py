import pyautogui
import time
import os

# Pega o caminho exato de onde este script está gravado
PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))

def teste_definitivo():
    # Monta o caminho completo para a imagem
    foto_botao = os.path.join(PASTA_PROJETO, "botao_busca.png")
    
    print(f"--- TESTE DE SEGURANCA ---")
    print(f"A tentar abrir a imagem em: {foto_botao}")

    # Verifica se o ficheiro existe mesmo antes de tentar usar
    if not os.path.exists(foto_botao):
        print(f"ERRO CRITICO: O ficheiro botao_busca.png nao esta na pasta!")
        print(f"Conteudo atual da pasta: {os.listdir(PASTA_PROJETO)}")
        return

    print("Imagem encontrada no disco! A procurar no ecra em 5 segundos...")
    print("ABRA O JACAD AGORA!")
    time.sleep(5)

    try:
        # Tenta localizar no ecra
        local = pyautogui.locateCenterOnScreen(foto_botao, confidence=0.8)
        
        if local:
            print(f"SUCESSO! Botao encontrado em: {local}")
            pyautogui.moveTo(local, duration=1)
        else:
            print("ERRO: Imagem carregada, mas nao encontrada no ecra do JACAD.")
            print("DICA: Tente tirar o print novamente usando Alt+PrintScreen.")
            
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    teste_definitivo()
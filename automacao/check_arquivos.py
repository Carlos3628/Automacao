import os

# Pega o local onde este script está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))
print(f"--- DIAGNÓSTICO ---")
print(f"O Python está olhando para a pasta: {pasta_atual}")
print(f"Arquivos que ele encontrou lá dentro:")

arquivos_na_pasta = os.listdir(pasta_atual)
for arquivo in arquivos_na_pasta:
    print(f" - {arquivo}")

# Verifica especificamente as imagens
imagens_necessarias = ['botao_busca.png', 'campo_vazio.png']
for img in imagens_necessarias:
    if img in arquivos_na_pasta:
        print(f"✅ {img} ENCONTRADO!")
    else:
        print(f"❌ {img} NÃO ENCONTRADO! (Verifique o nome/extensão)")

print(f"-------------------")
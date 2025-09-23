import requests
import os

def baixar_arquivo(url, caminho_destino):

    try:
        resposta = requests.get(url, stream=True)
        resposta.raise_for_status()  

        with open(caminho_destino, 'wb') as f:
            for chunk in resposta.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"\n\nDownload concluído.\nArquivo salvo em: {caminho_destino}\n")

    except requests.exceptions.RequestException as e:
        print(f"\nErro durante o download: {e}")





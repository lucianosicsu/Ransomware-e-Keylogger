from cryptography.fernet import Fernet, InvalidToken
import os
import sys

def carregar_chave():
    try:
        with open("chave.key", "rb") as f:
            return f.read()
    except FileNotFoundError:
        print("[ERRO] Arquivo 'chave.key' não encontrado. Impossível continuar.")
        sys.exit(1)

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    
    try:
        with open(arquivo, "rb") as file:
            dados = file.read()

        # Tenta descriptografar
        dados_descriptografados = f.decrypt(dados)

        with open(arquivo, "wb") as file:
            file.write(dados_descriptografados)

        print(f"[OK] {arquivo} restaurado.")

    except InvalidToken:
        print(f"[AVISO] {arquivo} ignorado (já descriptografado ou token inválido).")
    except PermissionError:
        print(f"[ERRO] Sem permissão para acessar {arquivo}.")
    except Exception as e:
        print(f"[ERRO] Falha desconhecida em {arquivo}: {e}")

def encontrar_arquivos(diretorio):
    lista = []

    if not os.path.exists(diretorio):
        print(f"[AVISO] O diretório '{diretorio}' não existe.")
        return lista

    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)

            # Ignora arquivos do próprio script e chave
            if nome not in ["ransomware.py", "descriptografar.py", "descriptografar.pyw"] and not nome.endswith(".key"):
                lista.append(caminho)

    return lista

def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")

    if not arquivos:
        print("Nenhum arquivo válido encontrado para processar.")
        return

    print("Iniciando a restauração dos arquivos...\n")

    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)

    print("\nProcesso finalizado.")


if _name_ == "_main_":
    main()

## Contribution
##Improved documentation by Pedro Muniz.
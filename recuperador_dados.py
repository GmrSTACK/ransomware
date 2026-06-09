import os
from cryptography.fernet import Fernet

def carregar_chave():
    # Carrega a chave que foi gerada pelo simulador
    return open("chave_secreta.key", "rb").read()

def descriptografar_pasta(nome_pasta, chave):
    fernet = Fernet(chave)
    
    for raiz, _, arquivos in os.walk(nome_pasta):
        for arquivo in arquivos:
            caminho_completo = os.path.join(raiz, arquivo)
            
            with open(caminho_completo, "rb") as f:
                dados_criptografados = f.read()
            
            try:
                # Desfaz a criptografia
                dados_originais = fernet.decrypt(dados_criptografados)
                
                with open(caminho_completo, "wb") as f:
                    f.write(dados_originais)
                print(f"Arquivo recuperado com sucesso: {arquivo}")
            except Exception as e:
                print(f"Erro ao descriptografar {arquivo}: {e}")

if __name__ == "__main__":
    pasta_teste = "./alvo_testes"
    print("[*] Iniciando processo de recuperação de dados...")
    try:
        chave_recuperacao = carregar_chave()
        descriptografar_pasta(pasta_teste, chave_recuperacao)
        print("[+] Todos os arquivos foram restaurados ao estado original.")
    except FileNotFoundError:
        print("[-] Erro: A chave secreta não foi encontrada. Não é possível descriptografar.")
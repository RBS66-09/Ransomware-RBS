import os
from cryptography.fernet import Fernet

BLAU = '\033[94m'
VERD = '\033[92m'
VERMELL = '\033[91m'
RESET = '\033[0m'

base_path = input(f"{BLAU}Introdueix la ruta dels arxius: {RESET}")
key_input = input(f"{BLAU}Introdueix la clau (Key) de desxifrat: {RESET}")

try:
    K = key_input.encode()
    cifer = Fernet(K)

    for root, dirs, files in os.walk(base_path):
        for file in files:
            if file.endswith('.locked'):
                filepath = os.path.join(root, file)
                original_filepath = filepath[:-7]

                try:
                    with open(filepath, 'rb') as f:
                        encrypted_data = f.read()

                    decrypted_data = cifer.decrypt(encrypted_data)

                    with open(original_filepath, 'wb') as f:
                        f.write(decrypted_data)

                    os.remove(filepath)

                    print(f"{VERD}[+] Arxiu desxifrat amb èxit: {original_filepath}{RESET}")

                except Exception as e:
                    print(f"[-] Error en desxifrar {filepath}: {e}")

    print(f"{VERMELL}Procés de desxifrat finalitzat a la ruta: {base_path}{RESET}")

except Exception as e:
    print(f"[!] Error en la clau o en inicialitzar el xifrat: {e}")
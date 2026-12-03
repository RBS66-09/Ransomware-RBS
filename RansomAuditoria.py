import os
from cryptography.fernet import Fernet

BLAU = '\033[94m'
VERD = '\033[92m'
VERMELL = '\033[91m'
RESET = '\033[0m'

K = Fernet.generate_key()
cifer = Fernet(K)

base_path = input(f"{BLAU}Introdueix la ruta dels arxius a xifrar: {RESET}")

for root, dirs, files in os.walk(base_path):
    for file in files:
        if file.endswith('.txt'):
            filepath = os.path.join(root, file)

            try:
                with open(filepath, 'rb') as f:
                    data = f.read()

                encrypted = cifer.encrypt(data)

                with open(filepath + '.locked', 'wb') as f:
                    f.write(encrypted)

                os.remove(filepath)

                print(f"{VERD}[+] Arxiu xifrat amb èxit: {filepath}{RESET}")

            except Exception as e:
                print(f"[-] Error en xifrar {filepath}: {e}")

print(f"{VERMELL}Procés de xifrat finalitzat a la ruta: {base_path}{RESET}")
print(f"{VERMELL}Key de desxifrat (guarda-la bé): {K.decode()}{RESET}")
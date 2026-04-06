import socket as sck #'sck' come alias della libreria 'socket'

HOST = '127.0.0.1' #indirizzo IP del client
PORT = 6000 #porta del client

def banner():
    print(r""" 
|__  $$__/       | $$__  $$                                                                      | $$  /$ | $$| $$                          | $$                    
   | $$          | $$  \ $$ /$$   /$$  /$$$$$$   /$$$$$$   /$$$$$$  /$$  /$$  /$$  /$$$$$$$      | $$ /$$$| $$| $$$$$$$   /$$$$$$   /$$$$$$ | $$  /$$$$$$   /$$$$$$ 
   | $$          | $$$$$$$ | $$  | $$ /$$__  $$ /$$__  $$ /$$__  $$| $$ | $$ | $$ /$$_____/      | $$/$$ $$ $$| $$__  $$ /$$__  $$ /$$__  $$| $$ /$$__  $$ /$$__  $$
   | $$          | $$__  $$| $$  | $$| $$  \__/| $$  \__/| $$  \ $$| $$ | $$ | $$|  $$$$$$       | $$$$_  $$$$| $$  \ $$| $$$$$$$$| $$$$$$$$| $$| $$$$$$$$| $$  \__/
   | $$          | $$  \ $$| $$  | $$| $$      | $$      | $$  | $$| $$ | $$ | $$ \____  $$      | $$$/ \  $$$| $$  | $$| $$_____/| $$_____/| $$| $$_____/| $$      
   | $$ /$$      | $$$$$$$/|  $$$$$$/| $$      | $$      |  $$$$$$/|  $$$$$/$$$$/ /$$$$$$$/      | $$/   \  $$| $$  | $$|  $$$$$$$|  $$$$$$$| $$|  $$$$$$$| $$      
   |__/|__/      |_______/  \______/ |__/      |__/       \______/  \_____/\___/ |_______/       |__/     \__/|__/  |__/ \_______/ \_______/|__/ \_______/|__/""")

if __name__ == "__main__":
    with sck.socket(sck.AF_INET, sck.SOCK_STREAM) as s: #creazione del Socket specificando famiglia e tipo di socket
        try:
            banner()

            s.connect((HOST, PORT))
            print(f"Connesso al server {HOST}:{PORT}")

            while True:
                # Menu decisioni:
                print("\n--- MENU OPERAZIONI ---")
                print("1. Trasformata di Burrows-Wheeler")
                print("0. Esci")
                
                scelta = input("Seleziona un'opzione: ")

                if scelta == "0":
                    print("Chiusura in corso...")
                    break
                elif scelta == "1":
                    parola = input(str("Inserisci la parola da trasformare: "))
                    s.sendall(parola.encode())
                    data = s.recv(1024)
                    print(f"RISULTATO DAL SERVER: {data.decode()}")
                else:
                    print("Scelta non valida.")

        except ConnectionRefusedError:
            print("Errore: Il server è spento.")

    print("Chiusura del client avvenuta con successo!")
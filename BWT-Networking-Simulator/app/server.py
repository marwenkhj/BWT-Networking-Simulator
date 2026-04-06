import socket as sck #'sck' come alias della libreria 'socket'
import threading #qui NON uso alias per non confondermi
import logica #importo il file con la funzione della trasformazione

HOST = '127.0.0.1' #indirizzo IP del client
PORT = 6000 #porta del client

def gestione_client(conn, addr):
    print(f"[NUOVO] Connessione da: {addr}")

    with conn:
            while True:
                try:
                    data = conn.recv(1024)
                    if not data:
                        break
                    
                    messaggio = data.decode().strip()
                    
                    risultato = logica.trasformata(messaggio) #esecuzione della trasformata
                    
                    conn.sendall(risultato.encode()) #invio del risultato

                except ConnectionResetError:
                    break
                except Exception as e:
                    print(f"Errore: {e}")
                    break
    print(f"[DISCONNESSO] {addr}")

if __name__ == "__main__":
    with sck.socket(sck.AF_INET, sck.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()

        print(f"SERVER ATTIVO")
        print(f"In ascolto su {HOST}:{PORT}")

        while True:
            conn, addr = s.accept()
            thread = threading.Thread(target=gestione_client, args=(conn, addr), daemon=True) #daemon=True chiude i thread se chiudi il server
            thread.start()
            print(f"CONNESSIONI ATTIVE: {threading.active_count() - 1}")
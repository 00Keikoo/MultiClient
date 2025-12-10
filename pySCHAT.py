#!/usr/bin/env python
from socket import *
import sys
import threading 

# SERVER SINGLE CLIENT

class TCPServer:
    def __init__(self):
        if len(sys.argv) != 3:
            print('Penggunaan:'+sys.argv[0]+' [ip_address] [nomor_port]')
            sys.exit(1)
        else:
            self.HOST = sys.argv[1]
            self.PORT = int(sys.argv[2])

    def Create(self):
        try:
            self.sockTCP = socket(AF_INET,SOCK_STREAM) 
            self.sockTCP.bind((self.HOST, self.PORT))
            self.sockTCP.listen(1)
        except:
            print('Socket error [ip dan port harus valid]')
            sys.exit()
        else:
            print('Server Message [tekan Ctrl-C untuk keluar]')
            print('--------------')
            print('Mendengarkan pada port ' + str(self.PORT))

    def Accept(self):
        koneksi, alamat = self.sockTCP.accept()
        print('Koneksi dari ' + str(alamat))
        while 1:
            data = koneksi.recv(1024)
            print('Pesan dari client >> ' + str(data))
            if not data:
                break
            if len(data) > 1:
                koneksi.send(('[' + str(data) + '] sudah diterima server.').encode())

    def Run(self):
        self.Create()
        self.Accept()
        
    def __del__(self):
        self.sockTCP.close()


# SERVER MULTI-CLIENT 
def handle_client(conn, addr):
    print(f"[MultiClient] Koneksi dari {addr}")
    while True:
        data = conn.recv(1024)
        if not data:
            break
        print(f"[MultiClient] Pesan dari {addr}: {data.decode()}")
        conn.send(f"Server menerima: {data.decode()}".encode())
    conn.close()

class MultiClientServer:
    def __init__(self, host, port):
        self.HOST = host
        self.PORT = port

    def run(self):
        server = socket(AF_INET, SOCK_STREAM)
        server.bind((self.HOST, self.PORT))
        server.listen(5)
        print(f"[MultiClient] Server listening on {self.HOST}:{self.PORT}")

        while True:
            conn, addr = server.accept()
            t = threading.Thread(target=handle_client, args=(conn, addr))
            t.start()
            print(f"[MultiClient] Client aktif: {threading.active_count()-1}")



# PROGRAM UTAMA (VERSI ASLI)

if __name__ == '__main__':
    # Commnent bila mau multiple server
    # TCPServer().Run()

    # Jika mau jalanin multi-client:
    server = MultiClientServer("0.0.0.0", 5000)
    server.run()

#!/usr/bin/env python
from socket import *
import sys


# VERSI ASLI — CLIENT SINGLE SERVER

class TCPClient:
    def __init__(self):
        if len(sys.argv) != 3:
            print('Penggunaan: ' + sys.argv[0] + ' [ip_server] [port]')
            sys.exit(1)
        else:
            self.HOST = sys.argv[1]
            self.PORT = sys.argv[2]
    
    def Create(self):
        try:
            self.sockTCP = socket(AF_INET, SOCK_STREAM)
            self.sockTCP.connect((self.HOST, int(self.PORT)))
            print('Terhubung ke server ' + self.HOST + ':' + self.PORT)
        except:
            print('Error: Tidak dapat terhubung ke server')
            sys.exit(1)
    
    def Send(self):
        while True:
            try:
                pesan = input('Masukkan pesan (ketik "quit" untuk keluar): ')
                if pesan.lower() == 'quit':
                    break
                self.sockTCP.send(pesan.encode())
                response = self.sockTCP.recv(1024)
                print('Response dari server: ' + response.decode())
            except:
                print('Error dalam komunikasi')
                break
    
    def Close(self):
        self.sockTCP.close()
        print('Koneksi ditutup')
    
    def Run(self):
        self.Create()
        self.Send()
        self.Close()


# VERSI TAMBAHAN — CLIENT MULTIPLE SERVER

class MultiServerClient:
    def __init__(self, server_list):
        self.servers = server_list

    def connect_to_all(self):
        for host, port in self.servers:
            try:
                s = socket(AF_INET, SOCK_STREAM)
                s.connect((host, port))
                print(f"[MultiServer] Terhubung ke {host}:{port}")
                s.send("Halo server".encode())
                balasan = s.recv(1024).decode()
                print(f"[MultiServer] Balasan: {balasan}")
                s.close()
            except:
                print(f"[MultiServer] Gagal konek ke {host}:{port}")


# PROGRAM UTAMA (VERSI ASLI)

if __name__ == '__main__':
    client = TCPClient()
    client.Run()

    # Jika mau pakai multi-server:
    # ms = MultiServerClient([
    #     ("192.168.1.10", 5000),
    #     ("192.168.1.11", 6000),
    # ])
    # ms.connect_to_all()

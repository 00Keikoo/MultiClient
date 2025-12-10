import socket
import sys
import threading  # untuk multi-client


welstr = (
    "\n\rSelamat datang di dr_slump chat server \n\r"
    "Powered by dr_slump Technology\n\r\n\r"
    "User Access Verification\n\r"
    "Password: "
)



# SINGLE CLIENT TELNET

class Net:
    def __init__(self):
        if len(sys.argv) != 3:
            print("Usage: " + sys.argv[0] + " <hostip> <port>")
            sys.exit(1)
        else:
            self.HOST = sys.argv[1]
            self.PORT = int(sys.argv[2])
            self.prompt = "chat> "

    def Create(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind((self.HOST, self.PORT))
        s.listen(2)

        print(f"Server listening on {self.HOST}:{self.PORT}")
        koneksi, alamat = s.accept()
        print("Koneksi dari:", alamat)

        koneksi.send(welstr.encode())
        stat = 0

        while True:
            data = koneksi.recv(100)
            if not data:
                break

            data = data.decode().strip()
            print("Data diterima:", data)

            if stat == 0:
                if data == "password":
                    stat = 1
                    koneksi.send("Anda masuk ke server\n\r".encode())
                    koneksi.send(self.prompt.encode())
                else:
                    koneksi.send("Password: ".encode())
            else:
                if data.startswith("hostname"):
                    host = data.split(" ")[1]
                    self.prompt = host + "> "
                    koneksi.send(self.prompt.encode())
                elif data == "keluar":
                    koneksi.close()
                    break
                else:
                    koneksi.send(self.prompt.encode())

        s.close()
        print("Server ditutup.")



# MULTI CLIENT TELNET

def handle_single(conn, addr):
    prompt = "chat> "
    stat = 0
    conn.send(welstr.encode())

    while True:
        data = conn.recv(100)
        if not data:
            break
        data = data.decode().strip()

        if stat == 0:
            if data == "password":
                stat = 1
                conn.send("Anda masuk ke server\n\r".encode())
                conn.send(prompt.encode())
            else:
                conn.send("Password: ".encode())
        else:
            if data.startswith("hostname"):
                host = data.split(" ")[1]
                prompt = host + "> "
                conn.send(prompt.encode())
            elif data == "keluar":
                break
            else:
                conn.send(prompt.encode())

    conn.close()
    print(f"[MultiClient-Single] {addr} disconnected")


class MultiClientSingle:
    def __init__(self, host, port):
        self.HOST = host
        self.PORT = port

    def run(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind((self.HOST, self.PORT))
        s.listen(10)
        print(f"[MultiClient-Single] Listening on {self.HOST}:{self.PORT}")

        while True:
            conn, addr = s.accept()
            t = threading.Thread(target=handle_single, args=(conn, addr))
            t.start()


# PROGRAM UTAMA (VERSI ASLI)
if __name__ == "__main__":
    # Net().Create()

    # Untuk menjalankan versi multi-client:
    server = MultiClientSingle("0.0.0.0", 5000)
    server.run()

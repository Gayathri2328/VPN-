import socket
from cryptography.fernet import Fernet 

key = b'jcd-fBQ-27pQZUUSXw6P4Bu1olJGhtz4CTyxq6o_jkY='
cipher = Fernet(key)

HOST = '127.0.0.1'   # Server IP (local testing)
PORT = 5555

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    print("[CLIENT] Connected to server")

    while True:
        message = input("Enter message (or 'exit'): ")
        if message.lower() == 'exit':
            break
        encrypted_message = cipher.encrypt(message.encode())
        client_socket.sendall(encrypted_message)
        response = client_socket.recv(1024)
        decrypted_response = cipher.decrypt(response).decode()
        print(f"[CLIENT] Server says: {decrypted_response}")

    client_socket.close()

if __name__ == "__main__":
    start_client()

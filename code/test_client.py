import socket
import struct
import protocol

HEADER = 13
PORT = 5050


SERVER = "127.0.0.1"
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

def send(msg):
    client.sendall(msg)
   




login_body = protocol.pack_login_body("SP25-BSE-010", "Ahmad")
login_header = protocol.pack_header(1,len(login_body),protocol.LOGIN,1,"abcd123")
#print(login_header)
# bytes = "abcd123".encode()
# string = b"abcd123"
# print(bytes)
# print(string)
# print(b"abcd123".decode())
# disconnect = protocol.pack_header(1,20,700,10, "abcd123")

send(login_header)
send(login_body)
response_header =  protocol.get_server_header(client.recv(HEADER))
response_body = protocol.unpack_body(client.recv(response_header["length"]))
print(response_header)
print(response_body)
# send(disconnect)
import socket
import struct
import protocol
from request_handlers import recv_exact

HEADER = 13
PORT = 5050
VERSION  = 1
num = 145

SERVER = "127.0.0.1"
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

def send(msg):
    client.sendall(msg)
   
def recv_exact(size):
    data = bytearray()
    while len(data) < size:
        chunk = client.recv(size - len(data))
        if not chunk:
            raise ConnectionError("Connection Error")
        data.extend(chunk)
    return bytes(data)

id = "SP25-BSE-"
id = id + str(num)

login_body = protocol.pack_login_body(id, "Akhtar")
login_header = protocol.pack_header(1,len(login_body),protocol.LOGIN,1,"abcd123")

send(login_header)
send(login_body)
response_header =  protocol.get_server_header(client.recv(HEADER))
response_body = protocol.unpack_body(client.recv(response_header["length"]))
token = response_body["token"]

print(response_header)
print(response_body)

heartbeat_header = protocol.pack_header(VERSION,0,protocol.HEARTBEAT,2,token)
send(heartbeat_header)
beat_res_header = protocol.get_server_header(client.recv(HEADER))
beat_res_body = protocol.unpack_body(client.recv(beat_res_header["length"]))

paper_header = protocol.pack_header(VERSION,0,protocol.GET_PAPER,3,token)
send(paper_header)
paper_res_head = protocol.get_server_header(client.recv(HEADER))
paper_res_body = protocol.unpack_body(recv_exact(paper_res_head["length"]))

save_body = protocol.pack_save_body(10,"D")
save_header = protocol.pack_header(VERSION,len(save_body), protocol.SAVE,5,token)

def recv_save_response():
    header = protocol.get_server_header(recv_exact(HEADER))
    body = protocol.unpack_body(recv_exact(header["length"]))
    return header, body

send(save_header)
send(save_body)
print(recv_save_response())  # OK_ACK

save_body_dup = protocol.pack_save_body(10,"D")
save_header_dup = protocol.pack_header(VERSION,len(save_body_dup), protocol.SAVE,4,token)

send(save_header_dup)
send(save_body_dup)
print(recv_save_response())  # DUPLICATE_ANSWER_ACK

# save_res_head = protocol.get_server_header(recv_exact(HEADER))
# save_res_body = protocol.unpack_body(recv_exact(save_res_head["length"]))

# save_body_tri = protocol.pack_save_body(20,"E")
# save_header_tri = protocol.pack_header(VERSION,len(save_body), protocol.SAVE,10,token)

# send(save_header_tri)
# send(save_body_tri)

save_res_head = protocol.get_server_header(recv_exact(HEADER))
save_res_body = protocol.unpack_body(recv_exact(save_res_head["length"]))


print(save_res_head)
print(save_res_body)

# print(beat_res_header)
# print(beat_res_body)
# print(paper_res_body)
# send(disconnect)
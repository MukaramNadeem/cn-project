import socket
import threading
import protocol
import json
import session
import countdown
import store 

def cleanup():
    print("working")

timer = countdown.Countdown(72000, cleanup)
timer.start()

PORT = 5050
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)
CLIENT_HEADER = 20
SERVER_HEADER = 13
VERSION = 1

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)

def handle_login(conn,header, body):
    token = session.add_connection(body["student_id"], conn)
    stored = store.insert_student(body)
    response = None
    login_ack = None
    if(stored == 1):
        response = protocol.pack_ack_body(protocol.LOGIN, timer.remaining(),token=token)
        login_ack = protocol.pack_header(VERSION,len(response),protocol.OK_ACK,header["seq"])
    else:
        login_ack = protocol.pack_header(VERSION,0,protocol.ERR_ACK,header["seq"])
    return (login_ack,response)

def handle_paper_request():
    pass

def handle_clients(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    connected = True
    while connected:
        data = conn.recv(CLIENT_HEADER)
        if not data:
            break

        header = protocol.get_client_header(data)
        message_length = header["length"]
        body = json.loads(conn.recv(message_length))
        print(header)

        match header["msg_type"]:
            case protocol.LOGIN:
                login_ack, response = handle_login(conn,header,body)
                conn.sendall(login_ack)
                if response:
                    conn.sendall(response)

            case protocol.HEARTBEAT:
                heartbeat_ack, response = handle_heartbeat(header)

    conn.close()

def send_ack(ack):
    server.sendall(ack)

def start():
    server.listen()
    print(f"[LISTENING] Server is listening on {SERVER}")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_clients, args=(conn, addr))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 2}")
   

print("[STARTING] Server is starting ...")
start()






def handle_resume():
    pass



def handle_save():
    pass

def handle_submit():
    pass

def handle_disconnect():
    pass

def handle_heartbeat():
    response = protocol.pack_ack_body(protocol.HEARTBEAT,timer.remaining())
    heartbeat_ack = protocol.pack_header(VERSION,len(response),protocol.)


#def prepare_ack(type, ):


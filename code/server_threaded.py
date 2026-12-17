import socket
import threading
import protocol
import request_handlers as req

PORT = 5050
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)
CLIENT_HEADER = 20
SERVER_HEADER = 13


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(ADDR)

def handle_clients(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    connected = True
    while connected:
        try:
            data = req.recv_exact(conn, CLIENT_HEADER)
        except ConnectionError:
            print(f"[DISCONNECTED] {addr}")
            break

        header = protocol.get_client_header(data)
        print(header)

        message_length = header["length"]
        if message_length != 0:
            body = protocol.unpack_body(req.recv_exact(conn , message_length))

        match header["msg_type"]:
            case protocol.LOGIN:
                login_ack, login_res = req.handle_login(conn,header,body)
                conn.sendall(login_ack)
                if login_res:
                    conn.sendall(login_res)

            case protocol.HEARTBEAT:
                beat_ack, beat_res = req.handle_heartbeat(header)
                conn.sendall(beat_ack)
                conn.sendall(beat_res)

            case protocol.GET_PAPER:
                paper_ack, paper_res = req.handle_paper_request(header)
                conn.sendall(paper_ack)
                conn.sendall(paper_res)

            case protocol.SAVE:
                save_ack, save_res = req.handle_save(header,body)
                conn.sendall(save_ack)
                conn.sendall(save_res)

            case protocol.SUBMIT:
                submit_ack, submit_res = req.handle_submit(header)
                conn.sendall(submit_ack)
                conn.sendall(submit_res)

            case protocol.RESUME:
                resume_ack, resume_res = req.handle_resume(conn, header)
                conn.sendall(resume_ack)
                conn.sendall(resume_res)

            case protocol.DISCONNECT:
                disconnect_ack = req.handle_disconnect(header)
                conn.sendall(disconnect_ack)
                
    conn.close()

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




#def prepare_ack(type, ):


import asyncio
import protocol
import time
import store
import session

SERVER = "127.0.0.1"
PORT = 5050
CLIENT_HEADER = 20
VERSION = 1
EXAM_DURATION = 72000
EXAM_END = time.monotonic() + EXAM_DURATION


async def handle_client(reader,writer):
    #get thread on which client is connected and print.
    address = writer.get_extra_info("peername") 
    print(f"Client Connected :  {address}")
    

    #get header from client using reader and process it using protocol function and print it.
    try:
        while True:
            header_bytes = await reader.readexactly(CLIENT_HEADER) 
            header = protocol.get_client_header(header_bytes)
            print("Header : ",header)
            
            #extract the body size from header and then do same as above.
            body_length = header["length"]
            body_bytes = await reader.readexactly(body_length)
            body = protocol.unpack_body(body_bytes)
            print("Body : ",body)
            
            #recognise message type
            match header["msg_type"]:
                case protocol.LOGIN:
                    print("Message Type : LOGIN")
                    stored = store.insert_student(body)
                    
                    if stored == 1:
                        token = session.create_session_token(body["student_id"])
                        store.insert_session(token,body["student_id"])
                        
                        response_body = protocol.pack_ack_body(
                            protocol.LOGIN,
                            remaining = EXAM_END - time.monotonic(),
                            token = token,
                        )
                        
                        
                        response_header = protocol.pack_header(
                            VERSION,
                            len(response_body),
                            protocol.OK_ACK,
                            header["seq"]
                        )
                    else:
                        response_header = protocol.pack_header(
                            VERSION,
                            0,
                            protocol.ERR_ACK,
                            header["seq"]
                        )
                        response_body = b""
                        
                    writer.write(response_header + response_body)
                    await writer.drain()
                
                
                
                    
                case protocol.HEARTBEAT:
                    print("Message Type : HEARTBEAT ")
                    remaining = max(0,EXAM_END - time.monotonic())
                    
                    response_body = protocol.pack_ack_body(
                        protocol.HEARTBEAT,
                        remaining,
                    )
                    
                    response_header = protocol.pack_header(
                        VERSION,
                        len(response_body),
                        protocol.OK_ACK,
                        header["seq"],
                    )
                    
                    writer.write(response_header + response_body)
                    await writer.drain()
                
                
                
                case _:
                    print("Unknown message type: ",header["msg_type"])
                
            
    except asyncio.IncompleteReadError as error:
        if(error.partial):
            print("Client disconnected while sending part of a message")
        else:
            print(f"Client closed the connection :{address}")
    finally:
        writer.close()
        await writer.wait_closed()
            


async def start():
    store.init_db()
    server = await asyncio.start_server(handle_client, SERVER, PORT)
    print(f"Listening on {SERVER}:{PORT}")

    
    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(start())
    
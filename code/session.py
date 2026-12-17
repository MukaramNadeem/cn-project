import secrets
import string
import store

connections = {}
ALPHABET = string.ascii_letters + string.digits

def create_session_token(student_id):
    while True:
        token = "".join(secrets.choice(ALPHABET) for _ in range(7))
        if token not in connections:
            connections[token] = {"student_id" : student_id,
                                  "answers" : {},
                                  "submitted" : False}
            return token

def add_connection(student_id, conn):
    token = create_session_token(student_id)
    connections[token]["connection"] = conn
    return token

def add_answer(token, qid, seq):
    saved = connections[token]["ans_seq"]
    if seq > saved.get(qid, 0): #default
        saved[qid] = seq

def add_submission(token):
    connections[token]["submitted"] = True

def resume_connection(token, new_conn):
    connections["token"]["connection"] = new_conn

def drop_connection(token):
    connections["token"]["connection"] = None


#loop every 31 seconds to check number of heartbeats , drop on max 3 losses.



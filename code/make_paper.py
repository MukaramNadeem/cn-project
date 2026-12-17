#ai generate code (claude)
import json, sys, random

# Usage: python make_paper.py [extra_kb]   (default 500)
extra_kb = int(sys.argv[1]) if len(sys.argv) > 1 else 500

Q = [
 ("Which layer of the TCP/IP model is responsible for end-to-end delivery between processes?",
  ["Link layer", "Network layer", "Transport layer", "Application layer"]),
 ("How many segments make up the TCP three-way handshake?",
  ["2", "3", "4", "5"]),
 ("Which flag combination does a server send in reply to a SYN?",
  ["ACK only", "SYN+ACK", "FIN+ACK", "RST"]),
 ("Which TCP state does the side that closes first end up in after the final ACK?",
  ["CLOSE_WAIT", "LISTEN", "TIME_WAIT", "SYN_RECV"]),
 ("What does the TCP receive window advertise?",
  ["Network bandwidth", "Free buffer space at the receiver", "Round-trip time", "Number of hops"]),
 ("Which mechanism lets a sender avoid overwhelming a slow receiver?",
  ["Congestion control", "Flow control", "Routing", "Fragmentation"]),
 ("What is the default initial SYN retransmission delay on most Linux kernels?",
  ["100 ms", "1 second", "10 seconds", "60 seconds"]),
 ("Which socket option disables Nagle's algorithm?",
  ["SO_KEEPALIVE", "SO_REUSEADDR", "TCP_NODELAY", "SO_RCVBUF"]),
 ("What is the main purpose of the listen() backlog argument?",
  ["Limit bytes per connection", "Bound the queue of pending connections", "Set the timeout", "Choose the port"]),
 ("Which protocol field identifies the sending application process?",
  ["IP address", "MAC address", "Source port", "TTL"]),
 ("What does a RST segment indicate?",
  ["Normal close", "Abrupt connection reset", "Window update", "Keep-alive probe"]),
 ("Which algorithm is the default TCP congestion control on modern Linux?",
  ["Reno", "Tahoe", "CUBIC", "Vegas"]),
 ("What does SO_KEEPALIVE help detect?",
  ["Packet reordering", "A dead or unreachable peer", "Slow DNS", "Wrong checksums"]),
 ("A SYN flood mainly exhausts which resource?",
  ["Disk space", "Half-open connection queue", "CPU cache", "DNS cache"]),
 ("Which defense mitigates SYN floods without storing per-connection state?",
  ["SYN cookies", "Nagle's algorithm", "Delayed ACK", "Window scaling"]),
 ("In Little's Law L = lambda x W, what does W represent?",
  ["Arrival rate", "Mean time in system", "Queue capacity", "Service rate"]),
 ("Which command shows per-connection RTT and cwnd on Linux?",
  ["ping", "ss -ti", "ls -l", "df -h"]),
 ("What is the purpose of a length prefix in a message protocol over TCP?",
  ["Encrypt the data", "Mark message boundaries in a byte stream", "Compress the data", "Speed up the handshake"]),
 ("Which HTTP-independent idea makes a repeated request safe to retry?",
  ["Idempotency", "Fragmentation", "Multiplexing", "Caching"]),
 ("What is the effect of packet loss on TCP throughput?",
  ["None", "It reduces the congestion window", "It raises the window", "It closes the connection"]),
]

random.seed(7)
questions = []
for i, (text, opts) in enumerate(Q, start=1):
    questions.append({
        "qid": i,
        "type": "mcq",
        "marks": 2,
        "text": text,
        "options": {k: v for k, v in zip("ABCD", opts)},
    })

# Extra written questions
questions.append({"qid": 21, "type": "short", "marks": 5,
  "text": "Explain why a SAVE must be acknowledged only after it is stored durably."})
questions.append({"qid": 22, "type": "short", "marks": 5,
  "text": "Describe how TCP_NODELAY changes the behavior of small request-response messages."})

# Filler so the paper download is large enough to test buffers and flow control
words = ["network", "segment", "window", "packet", "buffer", "socket", "queue", "ack", "loss", "delay"]
appendix = " ".join(random.choice(words) for _ in range(extra_kb * 1024 // 7))

paper = {
    "exam_id": "CN-MID-2026",
    "title": "Computer Networks Mid-Term Examination",
    "duration_seconds": 5400,
    "total_marks": 20 * 2 + 2 * 5,
    "instructions": [
        "Answer all questions.",
        "Answers are auto-saved every 30 seconds.",
        "Press Submit before the timer reaches zero."
    ],
    "questions": questions,
    "appendix_dummy": appendix,
}

with open("paper.json", "w") as f:
    json.dump(paper, f, separators=(",", ":"))


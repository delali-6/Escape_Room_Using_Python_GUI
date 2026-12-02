
import socket
import json

HOST = "0.0.0.0"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()

print(f"IoT controller listening on port {PORT}...")

try:
    while True:
        connection, address = server.accept()

        with connection:
            print(f"Connected by {address}")

            buffer = b""

            while b"\n" not in buffer:
                data = connection.recv(1024)

                if not data:
                    break

                buffer += data

            if b"\n" in buffer:
                message = buffer.split(b"\n", 1)[0]

                try:
                    event = json.loads(message.decode("utf-8"))
                    print("Received event:", event)

                    if event.get("event") == "puzzle1_solved":
                        print("Puzzle 1 completed!")

                    connection.sendall(b"ACK\n")

                except (json.JSONDecodeError, UnicodeDecodeError):
                    print("Invalid message received.")
                    connection.sendall(b"ERROR\n")

except KeyboardInterrupt:
    print("\nIoT controller stopped.")

finally:
    server.close()

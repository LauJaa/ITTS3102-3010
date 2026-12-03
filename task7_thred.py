
import serial
import threading

try:
    d = serial.Serial("COM34", 9600, timeout=0.1)
    print("Port ok")
except serial.SerialException:
    print("Port unavailable")
    exit()

def receive():
    while True:
        if d.in_waiting:
            rec = d.readline().decode(
                'ascii', errors='replace'
            ).strip()

            if rec:
                print(f"\nReceived: {rec}")

def send():
    while True:
        msg = input("Enter a message: ")

        d.write((msg + '\n').encode('ascii'))

        if msg == "BYE":
            break

    d.close()

# Run receiving in a separate thread
receiver = threading.Thread(target=receive, daemon=True)
receiver.start()

send()

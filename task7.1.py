
import serial
import msvcrt
import sys
import time

try:
    d = serial.Serial("COM34", 9600, timeout=0)
    print("Port ok")
except serial.SerialException:
    print("Port unavailable")
    sys.exit()

print("Type messages and press ENTER to send.")
print("Type BYE to exit.")

msg = ""

while True:

    # Check for incoming serial data
    if d.in_waiting:
        rec = d.readline().decode('ascii', errors='replace')

        if rec:
            print("\nReceived:", rec.strip())
            print("Enter message: " + msg, end="", flush=True)

    # Check whether a keyboard key was pressed
    if msvcrt.kbhit():
        char = msvcrt.getwch()

        if char == '\r':  # ENTER pressed
            print()

            d.write((msg + '\n').encode('ascii'))

            if msg == "BYE":
                break

            msg = ""
            print("Enter message: ", end="", flush=True)

        elif char == '\x08':  # Backspace
            msg = msg[:-1]

        else:
            msg += char
            print(char, end="", flush=True)

    time.sleep(0.01)

d.close()
print("Connection closed.")

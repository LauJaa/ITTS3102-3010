
import serial
import msvcrt
import sys
import time

# Open serial connection
try:
    d = serial.Serial("COM34", 9600, timeout=0)
    print("Port ok")
except serial.SerialException:
    print("Port unavailable")
    sys.exit()

print("XBee asynchronous communication started.")
print("Type a message and press ENTER to send.")
print("Type BYE to exit.\n")

# Buffers
tx_buffer = ""
rx_buffer = ""

print("Enter message: ", end="", flush=True)

while True:

    # --------------------------------
    # 1. RECEIVE incoming serial data
    # --------------------------------

    if d.in_waiting:
        data = d.read(d.in_waiting).decode(
            'ascii', errors='replace'
        )

        rx_buffer += data

        # Display only complete lines
        while '\n' in rx_buffer:
            line, rx_buffer = rx_buffer.split('\n', 1)

            print("\nReceived:", line.rstrip('\r'))

            # Restore current typing line
            print("Enter message: " + tx_buffer,
                  end="", flush=True)

    # --------------------------------
    # 2. CHECK keyboard input
    # --------------------------------

    if msvcrt.kbhit():

        char = msvcrt.getwch()

        # ENTER pressed
        if char == '\r':

            print()

            # Send message
            d.write((tx_buffer + '\n').encode('ascii'))

            # Exit if BYE
            if tx_buffer == "BYE":
                break

            tx_buffer = ""

            print("Enter message: ", end="", flush=True)

        # BACKSPACE pressed
        elif char == '\x08':

            if tx_buffer:
                tx_buffer = tx_buffer[:-1]
                print('\b \b', end="", flush=True)

        # Ignore special keys
        elif char in ('\x00', '\xe0'):
            if msvcrt.kbhit():
                msvcrt.getwch()

        # Normal character
        else:
            tx_buffer += char
            print(char, end="", flush=True)

    # Small delay to avoid excessive CPU usage
    time.sleep(0.01)

# --------------------------------
# 3. CLOSE serial connection
# --------------------------------

d.close()

print("\nConnection closed.")

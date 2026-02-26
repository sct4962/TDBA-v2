import serial
import time
import threading   
import config

charList = {}

# Import variable from config file
debugMode = config.debugMode
charlistConfig = config.charList
startBits = config.startBits
lengthBitsMessage = config.lengthBitsMessage
bitPerMessage = config.bitPerMessage
bitDelay = config.bitDelay

def setup():
    for index, char in enumerate(charlistConfig):
        charList[char] = index + 1
    
def DTB8(decimal):
    """
    Decimal to Binary (8 bits)
    """
    bits = ""
    for i in range(8):
        bits = str(decimal % 2) + bits
        decimal //= 2
    return bits

def B8TD(bits):
    """
    Binary (8 bits) to Decimal
    """
    reversedBits = bits[::-1]
    decimal = 0
    for i in range(len(reversedBits)):
        decimal += int(reversedBits[i]) * (2 ** i)     
    return decimal

def CTB(chars):
    """
    Char to Binary
    """
    bits = ""
    for char in chars:
        bitChar = DTB8(charList[char])
        bits += bitChar
    if debugMode:
        print(f"[DEBUG] Char: {chars} -> Bits: {bits}")
    return bits

def BTC(bitsList):
    """
    Binary to Char
    """
    char = ""
    for bits in bitsList:
        decimal = B8TD(bits)
        for key, value in charList.items():
            if value == decimal:
                char += key
    if debugMode:
        print(f"[DEBUG] Bits: {bitsList} -> Char: {char}")
    return char

def CsTB(chars):
    """
    Chars to Binary
    """
    bitsList = startBits
    bitsList += DTB8(len(chars))
    for char in chars:
        bitChar = CTB(char)
        bitsList += bitChar
    return bitsList

def BTCs(bitsList):
    """
    Binary to Chars
    """
    char = ""
    if bitsList.startswith(startBits):
        bitsList = bitsList[len(startBits):]
        bitLength = B8TD(bitsList[:lengthBitsMessage])
        bitsList = bitsList[lengthBitsMessage:]
        if debugMode:
            print(f"[DEBUG] Start bits: {startBits}")
            print(f"[DEBUG] Length bits message: {lengthBitsMessage}")
        for i in range(bitLength):
            bitInProcess = bitsList[:bitPerMessage]
            bitsList = bitsList[bitPerMessage:]
            char += BTC([bitInProcess])
    return char

def arduinoConnection():
    """
    Connect the Arduino to Shell
    """
    port = str(input("[INPUT] COM > "))
    try:
        arduino = serial.Serial("COM" + port, 9600)
        time.sleep(3)
    except serial.SerialException:
        print("[ERROR] Make sure the COM port is correct and the Arduino is connected.")     
    arduino.write(f"{bitDelay}\n".encode())
    while True:
        response = arduino.readline().decode().strip()
        if response == "connected":
            break
    print("[INFO] Arduino is connected")
    return arduino

def getMessage(arduino):
    """
    Read messages from Arduino
    """
    while True:
        arduinoMessage = arduino.readline().decode().strip()
        if arduinoMessage:
            print("\n[OUTPUT] " + BTCs(arduinoMessage)) 
            print("[INPUT] Message > ", end="", flush=True)

def sendMessage(arduino):
    """
    Send messages to Arduino
    """
    while True:
        message = input("[INPUT] Message > ")
        bitMessage = CsTB(message)  
        arduino.write((bitMessage + "\n").encode()) 


setup() # Create charList with config file
arduino = arduinoConnection() # Get the arduino connection

# Create thread for Read and Send messages
thread1 = threading.Thread(target=getMessage, args=(arduino,))        
thread2 = threading.Thread(target=sendMessage, args=(arduino,))

# Launch thread
thread1.start()
thread2.start()
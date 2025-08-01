from Crypto.Cipher import AES
import socket
import os
key = b"myrealkeyiscooll"
random = b"myrealkeyiscoold"

cipher = AES.new(key, AES.MODE_EAX, random)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost",9999))
file_size = os.path.getsize("rufus-4.5.exe")
file_name = "rufus-4.5.exe"
with open(file_name, "rb") as sfile:
    data = sfile.read()
encrypted = cipher.encrypt(data)
new_file_name = file_name[:-4] + "_copy" + file_name[-4:]
client.send(new_file_name.encode())
client.send(str(file_size).encode())
client.sendall(encrypted)
client.send(b"end")
client.close()

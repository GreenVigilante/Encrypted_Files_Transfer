from Crypto.Cipher import AES
import socket
import tqdm
key = b"myrealkeyiscooll"
random = b"myrealkeyiscoold"

cipher = AES.new(key, AES.MODE_EAX, random)

recvr = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
recvr.bind(("localhost",9999))
recvr.listen()

client, addr = recvr.accept()
file_name = client.recv(1024).decode()
print(file_name)
file_size = client.recv(1024).decode()
print(file_size)
done = False
file = open(file_name, "wb")
file_bytes = b""

progress = tqdm.tqdm(unit="B", unit_scale=True, unit_divisor=1000, total=int(file_size))

while not done:
    data = client.recv(1024)
    if file_bytes[-3:] == b"end":
        done = True
    else:
        file_bytes += data
    progress.update(1024)
file.write(cipher.decrypt(file_bytes))

file.close()
client.close()
recvr.close()
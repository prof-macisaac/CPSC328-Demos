from socket import *
serverName = 'localhost'
serverPort = 12000

# create socket
clientSocket = socket(AF_INET, SOCK_DGRAM)

# create message
message = input('Input lowercase sentence:')

# send message, specifying endpoint
clientSocket.sendto(message.encode("utf-8"),(serverName, serverPort))

# wait for response
modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
print(modifiedMessage.decode("utf-8"))

# close socket
clientSocket.close()
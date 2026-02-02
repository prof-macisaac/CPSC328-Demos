from socket import * 

serverName = 'localhost'
serverPort = 12001

# creates socket, second param indicates that socket is SOCK_STREAM which is TCP socket
clientSocket = socket(AF_INET, SOCK_STREAM) 

# initiates TCP connection, this will set it up and then we can send message as normal

clientSocket.connect((serverName,serverPort))

# program does not explicitly create a packet and attach the destination address to the packet as with UDP sockets
# client program drops bytes in the string sentence into the TCP connection

sentence = input('Input lowercase sentence:') 
clientSocket.send(sentence.encode())


modifiedSentence = clientSocket.recv(1024)
print('From Server: ', modifiedSentence.decode())
clientSocket.close()
# this will also close the connection
from socket import *

# choose port number
serverPort = 12001

# creates TCP socket
serverSocket = socket(AF_INET,SOCK_STREAM)
serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
# associate server port num with this socket
# this is our welcoming socket
serverSocket.bind(('',serverPort))
# server listens for TCP connection request, parameter specifies max number of queued connections
serverSocket.listen(1)

print('The server is ready to receive')
while True:
	# when client knocks, program invokes accept() method for serverSocket
	# creates a new socket, connectionSocket
	# now done with handshake
	# bytes can now be sent
	connectionSocket, addr = serverSocket.accept()

    # receive bytes at that socket
	sentence = connectionSocket.recv(1024)
	
    # convert into capitalized version
	capitalizedSentence = sentence.decode().upper()
	connectionSocket.send(capitalizedSentence.encode())
    # send data out the socket (TCP will hand fragmentation)
	
	# after we send the message back, we close the connection	
	connectionSocket.close()

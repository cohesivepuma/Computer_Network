from socket import * # import socket module

serverName = '127.0.0.1' # server name
serverPort = 12000 # server port

clientSocket = socket(AF_INET, SOCK_DGRAM) # create a socket object, AF_INET is the address family for IPv4, SOCK_DGRAM is the socket type for UDP

message = input('Input lowercase sentence:') # input the message to send to the server
clientSocket.sendto(message.encode(), (serverName, serverPort)) #convert the message from the string type to byte type
modifiedMessage, serverAddress = clientSocket.recvfrom(2048) #receive the message from the server,modifiedMessage is the message received from the server, serverAddress is the address of the server
print(modifiedMessage.decode()) #convert the message from the byte type to string type
clientSocket.close() #close the socket
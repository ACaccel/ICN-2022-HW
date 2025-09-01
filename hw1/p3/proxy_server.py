from fileinput import filename
from msilib.schema import File
from socket import *
import sys

if len(sys.argv) <= 1:
    print('Usage : "python proxy_server.py server_ip"\n[server_ip : It is the IP address of proxy server')
    sys.exit(2)

# Create a server socket, bind it to a port and start listening
TCPServerSocket = socket(AF_INET, SOCK_STREAM)
# TODO start
HOST, PORT = sys.argv[1], 5000
TCPServerSocket.bind((HOST, PORT))
TCPServerSocket.listen(5)
# TODO end

while True:
    # Strat receiving data from the client
    print('\nReady to serve...')
    # TODO start
    TCPClientSocket, Addr = TCPServerSocket.accept()
    # TODO end
    print('Received a connection from:', Addr)

    # Receive request from the client
    # TODO start
    RecvMessage = TCPClientSocket.recv(1024).decode('utf-8')
    # TODO end
    print(RecvMessage)

    # Extract the filename from the given message
    if RecvMessage == "":
        RecvMessage = "/ /"
    print(RecvMessage.split()[1])

    if RecvMessage.split()[1].partition(':')[0] == "http":
        Filename = (RecvMessage.split()[1].partition('/')[2].partition('/')[2]).partition('/')[2]
    else:
        Filename = RecvMessage.split()[1].partition('/')[2]
    print(Filename)
    FileExist = "false"
    FileToUse = "/" + Filename
    print(FileToUse)

    try:
        # Check whether the file exist in the cache
        f = open(FileToUse[1:], "r")
        DataInFile = f.readlines()
        FileExist = "true"

        # Proxy Server finds the file (cache hit) and generates a response message
        # Send the file back to the client
        TCPClientSocket.send(("HTTP/1.1 200 OK\r\n").encode('utf-8'))
        TCPClientSocket.send(("Content-Type:text/html\r\n\r\n").encode('utf-8'))
        # TODO start
        for line in DataInFile:
            TCPClientSocket.send(line.encode('utf-8'))
        # TODO end

        print('Read from cache')

    # Error handling if the file is not found in cache
    except IOError:
        if FileExist == "false":
            # Create a socket on the proxy server
            # TODO start
            SocketOnProxyServer = socket(AF_INET, SOCK_STREAM)
            # TODO end
            HostName = ""
            if RecvMessage.split()[1].partition(':')[0] == "http":
                HostName = RecvMessage.split()[1].split('/')[2]
            else:
                HostName = RecvMessage.split()[1].replace("www.", "", 1)
            print("host name is " + HostName)
            try:
                print("try to connect to the web_server")
                # Connect the socket to the web server port
                # TODO start
                serverHost = HostName.partition(':')[0]
                serverPort = int(HostName.partition(':')[2])
                SocketOnProxyServer.connect((serverHost, serverPort))
                # TODO end
                print("connected successfully")

                # Create a temporary file based on this socket
                FileObject = SocketOnProxyServer.makefile('rw', None)
                print("GET " + FileToUse + " HTTP/1.1\r\n")
                FileObject.write("GET " + FileToUse + " HTTP/1.1\r\n")
                FileObject.flush()
                FileObject.close()
                print("get the file successfully\n")

                # Read the response into buffer
                # TODO start
                buffer = SocketOnProxyServer.recv(1024).decode("utf-8")
                print(buffer, '\n')
                # TODO end

                if(buffer.split()[1] == "404"):
                    TCPClientSocket.send(b"HTTP/1.1 404 NOT FOUND\r\nContent-Type: text/html\r\n\r\n<h1>404 NOT FOUND</h1>")
                    print("404 NOT FOUND")
                    continue

                # Create a new copy in the cache for the requested file
                # Also send the response back to client socket and the corresponding file from cache
                TmpFile = open(Filename, "w")
                print("open the file successfully")
                # TODO start
                flag = False
                for letter in buffer:
                    if letter == '<':
                        flag = True
                    if flag == True:
                        TmpFile.write(letter)
                    TCPClientSocket.send(letter.encode("utf-8"))
                TmpFile.close()
                # TODO end
                
            except:
                print("Illegal request")
            SocketOnProxyServer.close()
        else:
            # HTTP response message for file is not found
            # TODO start
            TCPClientSocket.send(b"HTTP/1.1 404 NOT FOUND\r\nContent-Type: text/html\r\n\r\n<h1>404 NOT FOUND</h1>")
            print("404 NOT FOUND")
            # TODO end

    # Close the client sockets
    TCPClientSocket.close()
    # break

# Close the server socket
# TODO start
TCPServerSocket.close()
# TODO end

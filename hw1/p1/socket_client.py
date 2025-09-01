import socket
import time

with open('./client_log.txt', 'w') as logFile:
    logFile.write("The Client is running..\n")
    logFile.flush()
    print("Please wait a second...")

    # Configure the server IP with its corrosponding port number
    # Specify the TCP connection type and make connection to the server
    # TODO start
    HOST, PORT = "127.0.0.1", 2101
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    # TODO end

    Testcase = open('./p1_testcase', 'r')
    TestcaseContents = Testcase.readlines()
    Testcase.close()

    # Write the information of HOST and PORT to the client_log.txt
    # TODO start
    logFile.write("Connect to " + HOST + ", using port number " + str(PORT) + "\n")
    logFile.flush()
    # TODO end

    # Write result.log
    with open('./b09901078_p1_client_result.log', 'w') as result:
        result.write("The Client is running..\n")
        result.write("Connect to " + HOST + ", using port number " + str(PORT) + "\n")
        # Read test cases from p1_testcase
        # You can change the test case or create other test cases on your own
        for PreprossingLine in TestcaseContents:
            Line = PreprossingLine.strip()

            # For connection stability
            time.sleep(3)

            # Client sent the request to the server and receive the response from the server
            # TODO start
            if Line == 'N':
                result.write(Line + "\n")
                s.send(Line.encode())
                break;
            elif Line == 'Y':
                result.write(Line + "\n")
                s.send(Line.encode())
            else:
                result.write("Received the message from server: " + s.recv(1024).decode("utf-8") + "\n")
                result.write("Question: " + Line + "\n")
                s.send(Line.encode())

                output = s.recv(1024).decode("utf-8")
                result.write("Answer: " + output + "\n")
                result.write(s.recv(1024).decode("utf-8") + "\n")
            
            result.flush()
            # TODO end
    result.close()

    # Close the socket
    # TODO start
    s.close()
    # TODO end
logFile.close()

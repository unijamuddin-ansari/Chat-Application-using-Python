Real-Time GUI Chat Application using Python

A lightweight, two-way desktop chat application built with Python using Socket programming, Multi-threading, and Tkinter. This application allows seamless real-time communication between a server and a client over a local network.

Features

• Real-Time Two-Way Messaging: Instant message delivery between the server and client using TCP/IP sockets.
• Non-Blocking GUI: Uses Python threading to listen for incoming messages in the background without freezing the user interface.
• Clean Desktop Interface: Built with Tkinter, featuring a scrollable chat window, message input field, and send button.
• Zero External Dependencies: Runs entirely on Python's built-in standard libraries.

Technologies Used

• Language: Python 3
• Networking: socket module (TCP/IP)
• Concurrency: threading module
• GUI Framework: tkinter

Project Structure

Show Code

How to Run Locally

1. Clone the repository:bash
git clone https://github.com/unijamuddin-ansari/Chat-Application-using-Python.git
cd Chat-Application-using-Python
Use code with caution.
2. Start the Server first:
Open a terminal and run:bash
python server.py
Use code with caution.
3. Start the Client:
Open a second terminal window and run:bash
python client.py
Use code with caution.
(Make sure the host IP and port number in client.py match the server configuration.)

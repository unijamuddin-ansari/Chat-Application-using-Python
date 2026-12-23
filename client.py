import socket
import threading
import tkinter as tk

def receive_msg():
    while True:
        try:
            msg = client.recv(1024).decode('utf-8')
            if not msg: break
            txt_area.insert(tk.END, f"Server: {msg}\n")
        except: break

def send_msg():
    msg = entry.get()
    if msg:
        client.send(msg.encode('utf-8'))
        txt_area.insert(tk.END, f"Client: {msg}\n")
        entry.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("Client")

txt_area = tk.Text(root, height=20, width=50)
txt_area.pack(padx=10, pady=10)

entry = tk.Entry(root, width=40)
entry.pack(side=tk.LEFT, padx=10, pady=10)

btn = tk.Button(root, text="Send", command=send_msg)
btn.pack(side=tk.RIGHT, padx=10, pady=10)

# Socket Setup
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 55555))
threading.Thread(target=receive_msg, daemon=True).start()

root.mainloop()
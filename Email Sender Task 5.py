
#Email Sender
import tkinter as tk
from tkinter import messagebox
import smtplib
from email.message import EmailMessage


def send_email():
    sender_email = sender_entry.get()
    password = password_entry.get()
    receiver_email = receiver_entry.get()
    subject = subject_entry.get()
    message_body = message_text.get("1.0", tk.END)

    if not sender_email or not password or not receiver_email or not subject:
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        msg = EmailMessage()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject
        msg.set_content(message_body)

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        server.login(sender_email, password)

        server.send_message(msg)

        server.quit()

        messagebox.showinfo("Success", "Email Sent Successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{e}")


# Main Window
root = tk.Tk()
root.title("Email Sender App")
root.geometry("500x500")

# Sender Email
tk.Label(root, text="Sender Email").pack(pady=5)
sender_entry = tk.Entry(root, width=50)
sender_entry.pack()

# Password
tk.Label(root, text="App Password").pack(pady=5)
password_entry = tk.Entry(root, width=50, show="*")
password_entry.pack()

# Receiver Email
tk.Label(root, text="Receiver Email").pack(pady=5)
receiver_entry = tk.Entry(root, width=50)
receiver_entry.pack()

# Subject
tk.Label(root, text="Subject").pack(pady=5)
subject_entry = tk.Entry(root, width=50)
subject_entry.pack()

# Message
tk.Label(root, text="Message").pack(pady=5)
message_text = tk.Text(root, width=50, height=10)
message_text.pack()

# Send Button
send_btn = tk.Button(
    root,
    text="Send Email",
    command=send_email,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
)
send_btn.pack(pady=20)

root.mainloop()



    


    

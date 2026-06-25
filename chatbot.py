from tkinter import *

def reply():
    msg = e.get().lower()

    t.insert(END, "You : " + msg + "\n")

    if "hi" in msg or "hello" in msg:
        t.insert(END, "Bot : Hello!\n")

    elif "how are you" in msg:
        t.insert(END, "Bot : I am fine.\n")

    elif "name" in msg:
        t.insert(END, "Bot : I am a chatbot.\n")

    elif "bye" in msg:
        t.insert(END, "Bot : Goodbye!\n")

    else:
        t.insert(END, "Bot : I don't understand.\n")

    e.delete(0, END)

root = Tk()
root.title("Chatbot")

t = Text(root, height=15, width=50)
t.pack()

e = Entry(root, width=40)
e.pack()

Button(root, text="Send", command=reply).pack()

root.mainloop()

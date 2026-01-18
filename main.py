from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# Setting up Main Window
root = Tk()
root.title("Denomination Counter")
root.configure(bg="light blue")
root.geometry("650x400")

# Adding IMage using resize() method
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
label - Label(root, image=image, bg="Light blue")
label.place(x=180, y=20)

label = Label(root, text="Hey User! Welcome to Denomination Counter Application.", bg="Light blue")
label.place(relx=0.5, y=340, anchor=CENTER)

# Function to display a messagebox and proceed if OK is clicked
def msg():
    MsgBox = messagebox.showinfo("Alert", "Do you want to calculate the denomination count?")
    if MsgBox == "ok":
        topwin()

# Adding BUttons to the main window
button1 = Button(root, text="Let's get startes!", command=msg, bg="brown", fg="white")
button1.place(x=260, y=360)

# Function for opening new/top window
def topwin():
    top = Toplevel()
    top.title("Denominations Calclator")
    top.configure(bg="light grey")
    top.geometry("600x450")
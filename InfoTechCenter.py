# This will being laying out the intro

#possible window?
import tkinter as tk


window = tk.Tk()

window.title("Hello")

def on_click(event):
    ("Test")
window.bind("<Button-1>", on_click)

window.geometry("1000x600")
window.config(bg= "black")
main_label = tk.Label(window, text="Welcome Back",
bg= "blue",
fg= "white",
font= ("Times New Roman", 13), width=30, height=2)
main_label.place(x=350, y=100)


window.mainloop()

#print ("****************************\n")
#print ("\tWelcome back\n")
#print ("****************************")

#print ("\nDrive Safe")


# This will being laying out the intro

#possible window?
import tkinter as tk

window = tk.Tk()

window.title("Hello")

window.geometry("1000x600")
window.config(bg= "black")
main_label = tk.Label(window, text="Welcome Back",
bg= "blue",
fg= "white",
font= ("Times New Roman", 13))
main_label.place(x=20, y=50)

window.mainloop()

#print ("****************************\n")
#print ("\tWelcome back\n")
#print ("****************************")

#print ("\nDrive Safe")


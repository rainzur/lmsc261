import customtkinter as tk
import json

root = tk.CTk()
root.geometry('200x400')

def button_clicked(): #button command
    entry_text = entry.get() #entry.get() returns the entry's current text as a string.
    label.configure(text=entry_text) #.configure displays text/images inside tkinter window.
    #makes the entry text stay in the box

#text entry
entry = tk.CTkEntry(root, placeholder_text='Enter SSN')
entry.pack()

#button
button = tk.CTkButton(root, text='Submit', command=button_clicked)
button.pack()

#label
label = tk.CTkLabel(root, text='Your SSN')
label.pack()

root.mainloop()

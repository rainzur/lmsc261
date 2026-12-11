import random
import customtkinter as tk
from PIL import Image

root = tk.CTk()
root.geometry('850x500')
root.columnconfigure((0, 1, 2, 3), weight=1)
#button enter word
def button1_clicked():
    word = word.get()
    label.configure(text=word)
#button enter letter guess
def button2_clicked():
    sdlkfjasdf

#UI

#user1 input
#label
word = tk.CTkLabel(root, text="What is your word?")
word.grid(column=0, row=0, sticky='n', padx=10, pady=10)

#user input box
user1_input = tk.CTkEntry(root, placeholder_text='(enter your word here)')
user1_input.grid(column=1, row=1, sticky='ew', padx=10, pady=10)

#entry button
button1 = tk.CTkButton(root, text='Submit', command=button1_clicked)
button1.grid(column=1, row=2, sticky='ew', padx=(0,10), pady=10)

#temp label
label = tk.CTkLabel(root, text='word')
label.pack()

#user2 input
#guess label
guess_input = tk.CTkLabel(root, text="Guess a letter")
guess_input.grid(column=2, row=0, sticky='ew', padx=(0,10), pady=10)

#guess entry
user_guess = tk.CTkEntry(root)
user_guess.grid(column=2, row=2, sticky='ew', padx=10, pady=10)

#guess entry button
button2 = tk.CTkButton(root, text='Submit', command=button2_clicked)
button2.grid(column=5, row=0, sticky='ew', padx=(0,10), pady=10)

"""#image + layout
#frames
top_mid = customtkinter.CTkFrame(master=root, width=200, height=200)
top_mid.grid(row=1, column=1)

mid_left = customtkinter.CTkFrame(master=root, width=200, height=200)
mid_left.grid(row=2, column=0)

mid = customtkinter.CTkFrame(master=root, width=200, height=200)
mid.grid(row=2, column=1)

mid_right = customtkinter.CTkFrame(master=root, width=200, height=200)
mid_right.grid(row=2, column=2)

bot_left = customtkinter.CTkFrame(master=root, width=200, height=200)
bot_left.grid(row=3, column=0)

bot_mid = customtkinter.CTkFrame(master=root, width=200, height=200)
bot_mid.grid(row=3, column=1)

bot_right = customtkinter.CTkFrame(master=root, width=200, height=200)
bot_right.grid(row=3, column=2)

#images
#heads
head1_path = #head1 path
head1_image = Image.open(head1_path)
head1_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_h1image = ImageTk.PhotoImage(head1_image)

head2_path = 
head2_image = Image.open(head2_path)
head2_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_h2image = ImageTk.PhotoImage(head2_image)

head3_path = 
head3_image = Image.open(head3_path)
head3_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_h3image = ImageTk.PhotoImage(head3_image)

head4_path = 
head4_image = Image.open(head4_path)
head4_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_h4image = ImageTk.PhotoImage(head4_image)

#left arms
l_arm1_path = 
l_arm1_image = Image.open(l_arm1_path)
l_arm1_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_la1image = ImageTk.PhotoImage(l_arm1_image)

l_arm2_path = 
l_arm2_image = Image.open(l_arm2_path)
l_arm2_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_la2image = ImageTk.PhotoImage(l_arm2_image)

l_arm3_path = 
l_arm3_image = Image.open(l_arm3_path)
l_arm3_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_la3image = ImageTk.PhotoImage(l_arm3_image)

l_arm4_path = 
l_arm4_image = Image.open(l_arm4_path)
l_arm4_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_la4image = ImageTk.PhotoImage(l_arm4_image)

#right arms
r_arm1_path = 
r_arm1_image = Image.open(r_arm1_path)
r_arm1_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_ra1image = ImageTk.PhotoImage(r_arm1_image)

r_arm2_path = 
r_arm2_image = Image.open(r_arm2_path)
r_arm2_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_ra2image = ImageTk.PhotoImage(r_arm2_image)

r_arm3_path = 
r_arm3_image = Image.open(r_arm3_path)
r_arm3_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_ra3image = ImageTk.PhotoImage(r_arm3_image)

r_arm4_path = 
r_arm4_image = Image.open(r_arm4_path)
r_arm4_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_ra4image = ImageTk.PhotoImage(r_arm4_image)

#body
body1_path = #head1 path
body1_image = Image.open(body1_path)
body1_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_b1image = ImageTk.PhotoImage(body1_image)

body2_path = #head1 path
body2_image = Image.open(body2_path)
body2_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_b2image = ImageTk.PhotoImage(body2_image)

body3_path = #head1 path
body3_image = Image.open(body3_path)
body3_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_b3image = ImageTk.PhotoImage(body3_image)

body4_path = #head1 path
body4_image = Image.open(body4_path)
body4_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_b4image = ImageTk.PhotoImage(body4_image)

#l leg
l_leg1_path = 
l_leg1_image = Image.open(l_leg1_path)
l_leg1_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_ll1image = ImageTk.PhotoImage(l_leg1_image)

l_leg2_path = 
l_leg2_image = Image.open(l_leg2_path)
l_leg2_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_ll2image = ImageTk.PhotoImage(l_leg2_image)

l_leg3_path = 
l_leg3_image = Image.open(l_leg3_path)
l_leg3_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_ll3image = ImageTk.PhotoImage(l_leg3_image)

l_leg4_path = 
l_leg4_image = Image.open(l_leg4_path)
l_leg4_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_ll4image = ImageTk.PhotoImage(l_leg4_image)

#r leg
r_leg1_path = 
r_leg1_image = Image.open(r_leg1_path)
r_leg1_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_rl1image = ImageTk.PhotoImage(r_leg1_image)

r_leg2_path = 
r_leg2_image = Image.open(r_leg2_path)
r_leg2_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_rl2image = ImageTk.PhotoImage(r_leg2_image)

r_leg3_path = 
r_leg3_image = Image.open(r_leg3_path)
r_leg3_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_rl3image = ImageTk.PhotoImage(r_leg3_image)

r_leg4_path = 
r_leg4_image = Image.open(r_leg4_path)
r_leg4_image = image.resize((250, 250), Image.Resampling.LANCZOS)
photo_rl4image = ImageTk.PhotoImage(r_leg4_image)
"""
#body parts
head = [
    'head1',
    'head2',
    'head3',
    'head4'
]

l_arm = [
    'l_arm1',
    'l_arm2',
    'l_arm3',
    'l_arm4'
]

r_arm = [
    'r_arm1',
    'r_arm2',
    'r_arm3',
    'r_arm4'
]

body = [
    'body1',
    'body2',
    'body3',
    'body4'
]

l_leg = [
    'l_leg1',
    'l_leg2',
    'l_leg3',
    'l_leg4'
]

r_leg = [
    'r_aleg1',
    'r_leg2',
    'r_leg3',
    'r_leg4'
]

print(random.choice(head), 
random.choice(l_arm), 
random.choice(r_arm), 
random.choice(body),
random.choice(l_leg),
random.choice(r_leg))

root.mainloop()

'''character ideas: 
pirate, punk, doll, hippie girl'''
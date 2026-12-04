#UI
#text entry
import customtkinter as tk

root = tk.CTk()
root.geometry('850x500')
root.columnconfigure((0, 1, 2, 3), weight=1)

#Labels
Search_Answers = tk.CTkLabel(root, text="Search answers and difficulty:")
Search_Answers.grid(column=0, row=0, sticky='ew', padx=10, pady=10)
#date and # of answers entry
entry1 = tk.CTkEntry(root, placeholder_text='minimum date (yyyy-mm-dd)')
entry1.grid(column=1, row=0, sticky='ew', padx=10, pady=10)


entry2 = tk.CTkEntry(root, placeholder_text='Maximum date (yyyy-mm-dd)')
entry2.grid(column=2, row=0, sticky='ew', padx=(0,10), pady=10)

entry3 = tk.CTkEntry(root, placeholder_text='# of results')
entry3.grid(column=3, row=0, sticky='ew', padx=(0,10), pady=10)

#json shit
import requests
import json

url = "https://wordlehintstoday.org/api/v1/wordle/answers"
params = {
 "from": "2026-01-01",
 "to": "2026-01-31",
 "per_page": 100}

resp = requests.get(url, params=params, timeout=10)
data = resp.json()

#submit date and # results
def button_clicked():
    year1 = entry1.get()
    year2 = entry2.get()
    year3 = entry3.get()

    params["from"] = year1
    params["to"] = year2
    params["per_page"] = year3
    print("button pressed")

params = {
 "from": "2026-01-01",
 "to": "2026-01-31",
 "per_page": 100}

button1 = tk.CTkButton(root, text='Submit', command=button_clicked)
button1.grid(column=5, row=0, sticky='ew', padx=(0,10), pady=10)

label = tk.CTkLabel(root, text='Answers here')
label.grid(column=0, row=1, sticky='ew', padx=(0,10), pady=10)

root.mainloop()

for item in data.get("results", []):
    print(item["date"],
     f"Game #{item['game']}",
     item["answer"], 
     f"Difficulty: {item['difficulty']}")

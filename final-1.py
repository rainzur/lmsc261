#UI
#text entry
import customtkinter as tk


root = tk.CTk()
root.geometry('850x500')
root.columnconfigure((0, 1, 2, 3), weight=1)



#Labels
Ansr_srch_lbl = tk.CTk(root, text="Search answers and difficulty:")
Ansr_srch_lbl.grid(column=0, row=0, sticky='ew', padx=10, pady=10)

def combobox_callback(choice):
    print("combobox dropdown clicked:", choice)

    combobox = customtkinter.CTkComboBox(master=app,
                                        values=["option 1", "option 2"],
                                        command=combobox_callback)
    combobox.pack(padx=20, pady=10)
    combobox.set("option 2")  # set initial value
#date and # of answers entry hox
entry_box_1 = tk.CTkEntry(root, placeholder_text='minimum date (yyyy-mm-dd)')
entry_box_1.grid(column=1, row=0, sticky='ew', padx=10, pady=10)

entry_box_2 = tk.CTkEntry(root, placeholder_text='Maximum date (yyyy-mm-dd)')
entry_box_2.grid(column=2, row=0, sticky='ew', padx=(0,10), pady=10)

result_box_1 = tk.CTkEntry(root, placeholder_text='# of results')
result_box_1.grid(column=3, row=0, sticky='ew', padx=(0,10), pady=10)



def button_clicked():

    import requests
    import json

    params = {
    "from": "2026-01-01",
    "to": "2026-01-31",
    "per_page": 100}

    entry1 = (entry_box_1.get())
    entry2 = (entry_box_2.get())
    res1 = (result_box_1.get())

    params = {
        "from": str(entry1),
        "to": str(entry2),
        "per_page": res1}

    print(params)
    url = "https://wordlehintstoday.org/api/v1/wordle/"

    resp = requests.get(url, params=params, timeout=10)
    data = resp.json()
    print(resp)

    for item in data.get("results", []):
        print(item["date"], item["answer"], f"Difficulty: {item['difficulty']}")
    
        
button1 = tk.CTkButton(root, text='Submit', command=button_clicked)
button1.grid(column=5, row=0, sticky='ew', padx=(0,10), pady=10)

label = tk.CTkLabel(root, text='Answers here')
label.grid(column=0, row=1, sticky='ew', padx=(0,10), pady=10)

root.mainloop()
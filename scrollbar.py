from tkinter import *
root = Tk()
root.title("Listbox with Scrollbar")
root.geometry("400x300")
frame = Frame(root)
frame.pack(pady=20)
scrollbar = Scrollbar(frame)
scrollbar.pack(side=RIGHT, fill=Y)
listbox = Listbox(frame, width=40, height=10, yscrollcommand=scrollbar.set)
listbox.pack(side=LEFT, fill=BOTH)
scrollbar.config(command=listbox.yview)
items = ["Python", "Java", "C", "C++", "JavaScript",
         "HTML", "CSS", "SQL", "Machine Learning",
         "Data Science", "AI", "Cyber Security"]
for item in items:
    listbox.insert(END, item)
root.mainloop()
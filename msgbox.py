from tkinter import *
from tkinter import messagebox, filedialog
root = Tk()
root.title("Messagebox and File Dialog")
root.geometry("400x250")
def open_file():
    file = filedialog.askopenfilename(
        title="Open File",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file:
        messagebox.showinfo("File Selected", f"You selected:\n{file}")
def save_file():
    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file:
        messagebox.showinfo("File Saved", f"File saved as:\n{file}")
def show_message():
    messagebox.showwarning("Warning", "This is a warning message!")
def exit_app():
    if messagebox.askyesno("Exit", "Do you want to exit?"):
        root.quit()
Button(root, text="Open File", command=open_file, width=20).pack(pady=10)
Button(root, text="Save File", command=save_file, width=20).pack(pady=10)
Button(root, text="Show Message", command=show_message, width=20).pack(pady=10)
Button(root, text="Exit", command=exit_app, width=20).pack(pady=10)
root.mainloop()
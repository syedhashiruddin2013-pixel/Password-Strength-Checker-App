import tkinter as tk

def check_strength():
    password = entry.get()
    length = len(password)

    if length == 0:
        result.set("Please enter a password")
    elif length < 6:
        result.set("Weak")
    elif 6 <= length < 10:
        result.set("Moderate")
    else:
        result.set("Strong")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("300x200")

label = tk.Label(root, text="Enter Password:")
label.pack(pady=5)

entry = tk.Entry(root, show="*", width=25)
entry.pack(pady=5)

button = tk.Button(root, text="Check Strength", command=check_strength)
button.pack(pady=10)

result = tk.StringVar()
result_label = tk.Label(root, textvariable=result, font=("Arial", 12))
result_label.pack(pady=5)

root.mainloop()
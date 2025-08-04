import tkinter as tk

window = tk.Tk()
window.title("Length Converter App")
window.geometry("400x400")

tk.Label(window, text = "Enter length in inches").pack()
entry = tk.Entry(window)
entry.pack()

def convert():
    cm = float(entry.get()) * 2.54
    print("Length in cm:", cm)

tk.Button(window, text = "Convert", command = convert).pack()
result = tk.Label(window, text="")
result.pack()

window.mainloop()
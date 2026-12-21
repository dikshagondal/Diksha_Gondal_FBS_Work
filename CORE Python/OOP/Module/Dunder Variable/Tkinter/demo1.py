import tkinter as tk
root = tk.Tk()
root.title("This is my First GUI application")
root.geometry("500x600")
#tk.Label(root, text = "This is my First label", font = ("Comic Sans MS", 13, "bold"), bg = "Yellow", fg = "Blue").pack()

#tk.Label(root, text = "Left", font = ("Comic Sans MS", 13, "bold"), bg = "Yellow", fg = "Blue").pack(side = "left")

#tk.Label(root, text = "Right", font = ("Comic Sans MS", 13, "bold"), bg = "Yellow", fg = "Blue").pack(side = "right")

#tk.Label(root, text = "Top", font = ("Comic Sans MS", 13, "bold"), bg = "Yellow", fg = "Blue").pack(side = "top")

# l1 =tk.Label(root, text = "Bottom", font = ("Comic Sans MS", 13, "bold"), bg = "Yellow", fg = "Blue")
# l1.grid(row=0,column=1)
# tk.Label(root, text = "Enter Something").grid(row = 0, column = 1)
# entry = tk.Entry(root)
# entry.grid(row = 0, column = 2)
# l1 = tk.Label(root, font=("Comic Sans MS",18,"bold"),bg = "Yellow", fg = "Blue")
# l1.grid(row = 2, column = 2)
# def showdata():
#     data = entry.get()
#     #print(data)
#     l1.config(text = "WellCome to FBS" +data)
# b = tk.Button(root, text= "Submit",command=showdata)
# b.grid(row = 1, column = 2)

# py = tk.IntVar()
# check = tk.Checkbutton(root, text="Python", variable=py)
# check.pack()
# def show():
#     print(py.get())
# tk.Button(root, text="Submit", command = show).pack()    
from tkinter import ttk
progress = ttk.Progressbar(
    root, 
    orient= "horizontal",
    length=200, maximum = 100, 
    mode="determinate")
progress.pack()
root.mainloop()


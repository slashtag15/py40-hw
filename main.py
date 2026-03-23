from tkinter import *

root = Tk()
root.title("CM to Feet/Inches")
root.geometry("400x400")

Label(root, text="Type the length in cm below", font=("Arial", 20)).pack()

frmc = Frame(root, height=50, width=300)
frmc.pack_propagate(False)
frmc.pack()

cm = Entry(frmc, fg="#000000", font=("Arial", 20))
cm.pack()

def smt():
    try:
        cmm = float(cm.get())
        total_inches = cmm / 2.54

        feet = int(total_inches // 12)
        inches = total_inches % 12

        inc.config(text=f"{feet} ft {inches:.2f} in")
    except ValueError:
        inc.config(text="Enter a valid number!")

Button(root, text="Submit", font=("Arial", 20), command=smt).pack()

inc = Label(root, text="", font=("Arial", 20))
inc.pack()

root.mainloop()
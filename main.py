import datetime
from tkinter import*
from tkinter import messagebox
import pandas as pd
import os


window = Tk()
window.title("Member Manager")
window.geometry("400x300")
# FUNCTION FOR ENTERING MEMBERS,RECORDING THE TIME OF THE MEMBER ASIGMENT , INSERTING THEM IN A FILE

def enter_member():
    name = name_entry.get().strip()

    if not name:
        messagebox.showerror("Error", "Please enter a name.")
        return

    member_id = get_next_id()
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    new_member = {
        "ID": member_id,
        "Name": name,
        "Date of Subscription": time
    }

    if os.path.exists("members.xlsx"):
        df = pd.read_excel("members.xlsx")
        df = pd.concat([df, pd.DataFrame([new_member])], ignore_index=True)
    else:
        df = pd.DataFrame([new_member])

    df.to_excel("members.xlsx", index=False)

    messagebox.showinfo(
        "Success",
        f"Member added!\nID: {member_id}"
    )

    name_entry.delete(0, END)
    count_label.config(text=f"Members: {membercount()}")
# Function for numbering the ids
def get_next_id():
    try:
        with open("last_id.txt", "r") as file:
            last_id = int(file.read())
    except FileNotFoundError:
        last_id = 0

    next_id = last_id + 1

    with open("last_id.txt", "w") as file:
        file.write(str(next_id))

    return next_id
def delete_member():
    delete_id = id_entry.get()

    try:
        df = pd.read_excel("members.xlsx")

        if int(delete_id) in df["ID"].values:
            df = df[df["ID"] != int(delete_id)]
            df.to_excel("members.xlsx", index=False)

            messagebox.showinfo("Deleted", f"Member {delete_id} deleted.")
            count_label.config(text=f"Members: {membercount()}")
        else:
            messagebox.showerror("Error", "ID not found.")

    except FileNotFoundError:
        messagebox.showerror("Error", "members.xlsx not found.")

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid ID.")

    id_entry.delete(0, END)


def searchName():
    search_name = search_entry.get().strip()

    if not search_name:
        messagebox.showerror("Error", "Please enter a name.")
        return

    try:
        df = pd.read_excel("members.xlsx")

        results = df[df["Name"].str.contains(search_name, case=False, na=False)]

        if not results.empty:
            messagebox.showinfo("Found", results.to_string(index=False))
        else:
            messagebox.showerror("Not Found", "Member not found.")

    except FileNotFoundError:
        messagebox.showerror("Error", "members.xlsx not found.")

    search_entry.delete(0, END)
def membercount():
    try:
        df = pd.read_excel("members.xlsx")
        return len(df)
    except FileNotFoundError:
        return 0


Label(window, text="Member Name").pack()

name_entry = Entry(window, width=30)
name_entry.pack(pady=5)

Button(
    window,
    text="Add Member",
    command=enter_member
).pack(pady=10)

Label(window, text="Member ID to Delete").pack()

id_entry = Entry(window, width=30)
id_entry.pack(pady=5)

Button(
    window,
    text="Delete Member",
    command=delete_member
).pack(pady=10)
Label(window, text="Search Member").pack()

search_entry = Entry(window, width=30)
search_entry.pack(pady=5)

Button(
    window,
    text="Search Member",
    command=searchName
).pack(pady=10)

##member count text
count_label = Label(window, text=f"Members: {membercount()}")
count_label.place(x=10, y=280)








window.mainloop()
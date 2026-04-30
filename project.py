import tkinter as tk


root = tk.Tk()
root.title("University Event Manager")
root.geometry("400x550")




def save_info():
    name = entry1.get()
    id_num = entry2.get()
    dept = entry3.get()


    
    if name != "" and id_num != "":
        data_string = "Name: " + name + " | ID: " + id_num + " | Dept: " + dept
        list_box.insert(tk.END, data_string)
        file = open("database.txt", "a") 
        file.write(data_string + "\n")   
        file.close()                    
        entry1.delete(0, tk.END)
        entry2.delete(0, tk.END)
        entry3.delete(0, tk.END)





tk.Label(root, text="STUDENT EVENT REGISTRATION", font=("Arial", 12, "bold")).pack(pady=20)

tk.Label(root, text="Student Name:").pack()

entry1 = tk.Entry(root, justify='center')
entry1.pack(pady=5)

tk.Label(root, text="Student ID:").pack()
entry2 = tk.Entry(root, justify='center')
entry2.pack(pady=5)

tk.Label(root, text="Department:").pack()
entry3 = tk.Entry(root, justify='center')
entry3.pack(pady=5)

tk.Button(root, text="Register & Save", command=save_info, bg="green", fg="white", width=20).pack(pady=20)
list_box = tk.Listbox(root, width=50, height=10)
list_box.pack(pady=10)
root.mainloop()
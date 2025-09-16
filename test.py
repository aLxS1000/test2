def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected[0])

delete_btn = tk.Button(window, text="Удалить задачу", command=delete_task)
delete_btn.pack()
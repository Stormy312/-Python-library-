#Main Application Window
import tkinter as tk

def show_view(view_name):
    for widget in content.winfo_children():
        widget.destroy()
    if view_name == "Books":
        tk.Label(content, text="Books Management View", font=("Segoe UI", 16, "bold")).pack(pady=20)
    elif view_name == "Members":
        tk.Label(content, text="Members Management View", font=("Segoe UI", 16, "bold")).pack(pady=20)
    else:
        tk.Label(content, text="Welcome!", font=("Segoe UI", 16, "bold")).pack(pady=20)

app = tk.Tk()
app.title("Library Management System")
app.geometry("700x400")

# Sidebar
sidebar = tk.Frame(app, width=180, bg="#e0e0e0")
sidebar.pack(side="left", fill="y")
tk.Label(sidebar, text="Navigation", font=("Segoe UI", 12, "bold"), bg="#e0e0e0").pack(pady=10)
tk.Button(sidebar, text="Books Management", command=lambda: show_view("Books")).pack(fill="x", padx=10, pady=5)
tk.Button(sidebar, text="Members Management", command=lambda: show_view("Members")).pack(fill="x", padx=10, pady=5)

# Content area
content = tk.Frame(app, bg="#f7f7fb")
content.pack(side="left", fill="both", expand=True)

show_view("Home")

app.mainloop()

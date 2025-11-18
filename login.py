import tkinter as tk


class LoginApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Form Login")
        self.geometry("300x200")

    
        self.frame = tk.Frame(self)
        self.frame.pack(pady=10)


        tk.Label(self.frame, text="Username:").grid(
            row=0, column=0, padx=5, pady=5)
        self.username_entry = tk.Entry(self.frame)
        self.username_entry.grid(row=0, column=1, padx=5, pady=5)

        
        tk.Label(self.frame, text="Password:").grid(
            row=1, column=0, padx=5, pady=5)
        self.password_entry = tk.Entry(self.frame, show="*")
        self.password_entry.grid(row=1, column=1, padx=5, pady=5)

        
        self.login_button = tk.Button(self, text="Login", command=self.login)
        self.login_button.pack(pady=5)

       
        self.status_label = tk.Label(self, text="Silakan login")
        self.status_label.pack(pady=5)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if username == "malik" and password == "1234":
            self.status_label.config(text="Login berhasil!")
        else:
            self.status_label.config(text="Username atau password salah")


if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox
from main_gui_complex import RTRWApp
import sys
from datetime import datetime

class LoginApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("RT/RW Login - Smart System")
        self.root.geometry("450x380")
        self.root.resizable(True, True)
        self.root.configure(bg='#2c3e50')
        
        # Center window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - 225
        y = (self.root.winfo_screenheight() // 2) - 190
        self.root.geometry(f"450x380+{x}+{y}")
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header = tk.Label(self.root, text="🏘️ RT/RW Login", 
                         font=('Segoe UI', 24, 'bold'), bg='#2c3e50', fg='#1abc9c')
        header.pack(pady=30)
        
        # Form frame
        form_frame = tk.Frame(self.root, bg='#34495e', relief='raised', bd=2)
        form_frame.pack(pady=20, padx=50, fill='x')
        
        # Username
        tk.Label(form_frame, text="Username", font=('Segoe UI', 12), 
                bg='#34495e', fg='white').pack(pady=15)
        self.username_var = tk.StringVar()
        username_entry = tk.Entry(form_frame, textvariable=self.username_var, font=('Segoe UI', 12),
                                 relief='solid', bd=1, bg='white')
        username_entry.pack(pady=5, padx=30, ipady=10, fill='x')
        username_entry.focus()  # Auto focus
        
        # Password
        tk.Label(form_frame, text="Password", font=('Segoe UI', 12), 
                bg='#34495e', fg='white').pack(pady=(25,0))
        self.password_var = tk.StringVar()
        password_entry = tk.Entry(form_frame, textvariable=self.password_var, show="*", font=('Segoe UI', 12),
                                 relief='solid', bd=1, bg='white')
        password_entry.pack(pady=5, padx=30, ipady=10, fill='x')
        password_entry.bind('<Return>', lambda e: self.login())
        
        # Buttons frame with better spacing
        btn_frame = tk.Frame(form_frame, bg='#34495e')
        btn_frame.pack(pady=30)
        
        # Login button with hover effect
        login_btn = tk.Button(btn_frame, text="🔐  LOGIN", command=self.login,
                             font=('Segoe UI', 12, 'bold'), bg='#1abc9c', fg='white',
                             bd=0, padx=40, pady=12, cursor='hand2', relief='flat',
                             activebackground='#16a085', activeforeground='white')
        login_btn.pack(side='left', padx=15)
        
        # Register button
        reg_btn = tk.Button(btn_frame, text="📝 REGISTER", command=self.register,
                           font=('Segoe UI', 11, 'bold'), bg='#3498db', fg='white',
                           bd=0, padx=35, pady=12, cursor='hand2', relief='flat',
                           activebackground='#2980b9', activeforeground='white')
        reg_btn.pack(side='right', padx=15)
        
        # Status
        self.status_label = tk.Label(self.root, text="👤 admin/admin123 | 👤 user/user123", 
                                   font=('Segoe UI', 10, 'italic'), bg='#2c3e50', fg='#95a5a6')
        self.status_label.pack(pady=15)
    
    def login(self):
        username = self.username_var.get()
        password = self.password_var.get()
        
        # Simple auth (admin/user - replace with DB later)
        users = {
            'admin': {'pass': 'admin123', 'role': 'admin'},
            'user': {'pass': 'user123', 'role': 'user'}
        }
        
        if username in users and users[username]['pass'] == password:
            role = users[username]['role']
            self.status_label.config(text=f"Login berhasil sebagai {role.upper()}", fg='#27ae60')
            self.root.after(1000, lambda: self.route_by_role(role))
        else:
            self.status_label.config(text="❌ Username/password salah!", fg='#e74c3c')
    
    def register(self):
        messagebox.showinfo("Register", "Fitur register akan ditambahkan (DB integration)")
    
    def route_by_role(self, role):
        """Route berdasarkan role"""
        self.root.destroy()
        
        if role == 'admin':
            # Full admin GUI
            import main_gui_complex
            root = tk.Tk()
            app = main_gui_complex.RTRWApp(root)
            root.mainloop()
        else:
            # User dashboard (index.py simplified)
            import index
            root = tk.Tk()
            app = index.RTRWApp(root)
            index.main()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = LoginApp()
    app.run()
import customtkinter as ctk
from tkinter import messagebox, filedialog
import smtplib, os, threading
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.utils import formataddr

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class EmailApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("PyMailer Bot")
        self.iconbitmap("logo.ico")
        self.geometry("500x850") 
        
        self.attachment_path = None
        self.recipients = []
        self.create_ui()
        
    def create_ui(self):
        main = ctk.CTkFrame(self)
        main.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(main, text="Email Automation", font=("Arial", 24, "bold")).pack(pady=(0, 20))
        
        self.entries = {}
        fields = [("Name", "Your Name", ""), ("Email", "your@gmail.com", ""), 
            ("Password", "App Password", "*"), ("SMTP", "smtp.gmail.com", "")]
        
        for label, placeholder, show in fields:
            row = ctk.CTkFrame(main, fg_color="transparent")
            row.pack(fill="x", pady=2)
            ctk.CTkLabel(row, text=f"{label}:", width=100, anchor="w").pack(side="left")
            entry = ctk.CTkEntry(row, placeholder_text=placeholder, show=show)
            entry.pack(side="left", fill="x", expand=True)
            if placeholder == "smtp.gmail.com": entry.insert(0, placeholder)
            self.entries[label] = entry

        # Recipients
        rec_frame = ctk.CTkFrame(main)
        rec_frame.pack(fill="x", pady=15)
        
        manual_row = ctk.CTkFrame(rec_frame, fg_color="transparent")
        manual_row.pack(fill="x", padx=10, pady=10)
        self.recipient_entry = ctk.CTkEntry(manual_row, placeholder_text="Enter email(s)...")
        self.recipient_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
        ctk.CTkButton(manual_row, text="Add", command=self.add_recipient, width=60).pack(side="right")

        btn_row = ctk.CTkFrame(rec_frame, fg_color="transparent")
        btn_row.pack(fill="x", padx=10, pady=(0,10))
        ctk.CTkButton(btn_row, text="Load File", command=self.load_file, width=100).pack(side="left")
        ctk.CTkButton(btn_row, text="Clear", command=self.clear_recipients, width=80, fg_color="#922b21").pack(side="left", padx=5)
        self.count_label = ctk.CTkLabel(btn_row, text="Count: 0")
        self.count_label.pack(side="right")

        self.recipients_box = ctk.CTkTextbox(rec_frame, height=80)
        self.recipients_box.pack(fill="x", padx=10, pady=(0, 10))
        
        # Content Section
        self.subject_entry = ctk.CTkEntry(main, placeholder_text="Subject")
        self.subject_entry.pack(fill="x", pady=5)
        
        self.message_box = ctk.CTkTextbox(main, height=150)
        self.message_box.pack(fill="both", expand=True, pady=5)
        
        att_row = ctk.CTkFrame(main, fg_color="transparent")
        att_row.pack(fill="x", pady=5)
        ctk.CTkButton(att_row, text="Attach File", command=self.attach_file).pack(side="left")
        self.att_label = ctk.CTkLabel(att_row, text="No file", text_color="gray")
        self.att_label.pack(side="left", padx=10)

        self.status_label = ctk.CTkLabel(main, text="")
        self.status_label.pack()

        ctk.CTkButton(main, text="Send Emails", command=self.send_emails, height=40, fg_color="green").pack(fill="x", pady=10)

    def validate_and_add(self, email_list):
        """Helper to remove duplicate validation code"""
        added = 0
        for email in email_list:
            email = email.strip()
            if email and '@' in email and email not in self.recipients:
                self.recipients.append(email)
                added += 1
        self.update_display()
        return added

    def add_recipient(self):
        input_data = self.recipient_entry.get().split(',')
        if self.validate_and_add(input_data):
            self.recipient_entry.delete(0, 'end')
        else:
            messagebox.showwarning("Warning", "Invalid email or already added")

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text/CSV", "*.txt *.csv")])
        if file_path:
            with open(file_path, 'r') as f:
                self.validate_and_add(f.readlines())

    def clear_recipients(self):
        self.recipients = []
        self.update_display()

    def update_display(self):
        self.recipients_box.delete("1.0", "end")
        self.recipients_box.insert("1.0", "\n".join(self.recipients))
        self.count_label.configure(text=f"Count: {len(self.recipients)}")

    def attach_file(self):
        if path := filedialog.askopenfilename():
            self.attachment_path = path
            self.att_label.configure(text=os.path.basename(path), text_color="white")

    def send_emails(self):
        data = {k: v.get().strip() for k, v in self.entries.items()}
        subject = self.subject_entry.get().strip()
        msg_text = self.message_box.get("1.0", "end").strip()

        if not all([data['Email'], data['Password'], self.recipients, subject, msg_text]):
            return messagebox.showerror("Error", "Missing required fields")
        
        threading.Thread(target=self.send_thread, args=(data, subject, msg_text), daemon=True).start()

    def send_thread(self, data, subject, message):
        try:
            self.status_label.configure(text="Connecting...")
            # Use '587' as default if not specified elsewhere (logic simplified)
            with smtplib.SMTP(data['SMTP'], 587) as server:
                server.starttls()
                server.login(data['Email'], data['Password'])
                
                for i, rec in enumerate(self.recipients, 1):
                    self.status_label.configure(text=f"Sending {i}/{len(self.recipients)}...")
                    msg = MIMEMultipart()
                    msg['From'] = formataddr((data['Name'] or data['Email'], data['Email']))
                    msg['To'], msg['Subject'] = rec, subject
                    msg.attach(MIMEText(message, 'plain'))

                    if self.attachment_path:
                        with open(self.attachment_path, 'rb') as f:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(f.read())
                        encoders.encode_base64(part)
                        part.add_header('Content-Disposition', f'attachment; filename={os.path.basename(self.attachment_path)}')
                        msg.attach(part)
                    
                    server.send_message(msg)
            
            messagebox.showinfo("Done", "All emails sent!")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            self.status_label.configure(text="")

if __name__ == "__main__":
    EmailApp().mainloop()
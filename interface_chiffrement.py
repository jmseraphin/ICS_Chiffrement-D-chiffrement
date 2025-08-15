#!/usr/bin/env python3
import os
import pyperclip
import tkinter as tk
from tkinter import messagebox
import webbrowser
from cryptography.fernet import Fernet
from fpdf import FPDF

# function chiffrement et déchiffrement
def chiffrer():
    message = entry_message.get()
    if not message:
        messagebox.showwarning("insuffisant", "entre votre message!")
        return
    global key, cipher, encrypted
    key = Fernet.generate_key()
    cipher = Fernet(key)
    encrypted = cipher.encrypt(message.encode())
    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, f"🔐 Message chiffré:\n{encrypted.decode()}\n\n🔑 Clé:\n{key.decode()}")

def dechiffrer():
    try:
        encrypted_input = entry_message.get().encode()
        key_input = entry_key.get().encode()
        cipher = Fernet(key_input)
        decrypted = cipher.decrypt(encrypted_input).decode()
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, f"🔓 Message déchiffré:\n{decrypted}")
    except Exception as e:
        messagebox.showerror("Erreur", "Clé ou message chiffré incorrect!")

def export_pdf():
    contenu = text_output.get("1.0", tk.END).strip()
    if not contenu:
        messagebox.showwarning("vide", "aucune chose exportée")
        return
    contenu = contenu.replace("🔐", "").replace("🔓", "").replace("🔑", "")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)  
    for line in contenu.split('\n'):
        try:
            pdf.cell(200, 10, txt=line, ln=True)
        except:
            pdf.cell(200, 10, txt="[Caractère non supporté]", ln=True)
    pdf.output("resultat_crypto.pdf")
    messagebox.showinfo("Vita", "✅ Exporté en PDF: resultat_crypto.pdf")

def envoyer_par_mail():
    contenu = text_output.get("1.0", tk.END).strip()
    if not contenu:
        messagebox.showwarning("vide", "aucun contenu à envoyer")
        return
    subject = "Message chiffré / déchiffré"
    body = contenu.replace("\n", "%0D%0A")
    mailto_link = f"mailto:?subject={subject}&body={body}"
    webbrowser.open(mailto_link)

def envoyer_par_whatsapp():
    contenu = text_output.get("1.0", tk.END).strip()
    if not contenu:
        messagebox.showwarning("vide", "aucun contenu à envoyer")
        return
    try:
        pyperclip.copy(contenu)  # Copier automatique
        os.system("nohup /snap/bin/whatsapp-electron &") 
        messagebox.showinfo("Info", "📋 Message copié. Ouvrez WhatsApp et faites Ctrl+V")
    except Exception as e:
        messagebox.showerror("Erreur", f"Erreur en ouvrant WhatsApp: {e}")

# interface graphique
root = tk.Tk()
root.title("Chiffrement/Déchiffrement")
root.geometry("750x580")

label_message = tk.Label(root, text="✉️ Message ou Message chiffré:")
label_message.pack()
entry_message = tk.Entry(root, width=90)
entry_message.pack(pady=5)

label_key = tk.Label(root, text="🔑 Clé (seulement déchiffrement):")
label_key.pack()
entry_key = tk.Entry(root, width=90)
entry_key.pack(pady=5)

frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

btn_chiffre = tk.Button(frame_btn, text="🔐 Chiffrer", command=chiffrer)
btn_chiffre.grid(row=0, column=0, padx=10)

btn_dechiffre = tk.Button(frame_btn, text="🔓 Déchiffrer", command=dechiffrer)
btn_dechiffre.grid(row=0, column=1, padx=10)

btn_export = tk.Button(frame_btn, text="📄 Exporter en PDF", command=export_pdf)
btn_export.grid(row=0, column=2, padx=10)

btn_email = tk.Button(frame_btn, text="📧 Envoyer par Email", command=envoyer_par_mail)
btn_email.grid(row=0, column=3, padx=10)

btn_whatsapp = tk.Button(frame_btn, text="📱 Envoyer par WhatsApp", command=envoyer_par_whatsapp)
btn_whatsapp.grid(row=1, column=0, columnspan=4, pady=10)

text_output = tk.Text(root, height=15)
text_output.pack(pady=10)

root.mainloop()

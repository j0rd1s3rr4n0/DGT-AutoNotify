import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import threading
import time as tt
import datetime
import webbrowser
from onlyselenium import DGTWhatsAppBot

class DGTApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("DGT WhatsApp Bot")
        self.geometry("300x250")
        self.resizable(False, False)
        self.create_widgets()

    def create_widgets(self):
        frm = ttk.Frame(self, padding=10)
        frm.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frm, text="Número WhatsApp:").grid(row=0, column=0, sticky="e")
        self.entry_num = ttk.Entry(frm)
        self.entry_num.grid(row=0, column=1, sticky="ew")
        self._add_placeholder(self.entry_num, '+34123456789')


        ttk.Label(frm, text="DNI:").grid(row=1, column=0, sticky="e")
        self.entry_dni = ttk.Entry(frm, validate='focusout', validatecommand=(self.register(self.validate_dni), '%P'))
        self.entry_dni.grid(row=1, column=1, sticky="ew")
        #self.entry_dni.config(validate="key", validatecommand=(self.register(self.validate_dni), '%P'))

        ttk.Label(frm, text="Fecha Examen:").grid(row=2, column=0, sticky="e")
        self.date_exam = DateEntry(frm, date_pattern='dd/MM/yyyy')
        self.date_exam.grid(row=2, column=1, sticky="ew")
        self.date_exam.bind('<<DateEntrySelected>>', self.validate_date)

        ttk.Label(frm, text="Fecha Nacimiento:").grid(row=3, column=0, sticky="e")
        self.date_birth = DateEntry(frm, date_pattern='dd/MM/yyyy')
        self.date_birth.grid(row=3, column=1, sticky="ew")
        self.date_birth.bind('<<DateEntrySelected>>', self.validate_date)


        ttk.Label(frm, text="Permiso:").grid(row=4, column=0, sticky="e")
        self.combo_perm = ttk.Combobox(frm, values=["", "A", "AM", "AML", "A1", "A2", "B", "EB", "B96", "C", "EC","C1", "EC1", "D", "ED", "D1", "ED1", "LCC", "LCM", "LVA","BC", "CI", "CX1", "C7", "RPV"], state="readonly")
        self.combo_perm.grid(row=4, column=1, sticky="ew")
        self.combo_perm.current(1)

        frm.grid_columnconfigure(1, weight=1)

        self.btn_start = ttk.Button(frm, text="Enviar por WhatsApp", command=self.on_start)
        self.btn_start.grid(row=5, column=0, columnspan=2, pady=10)
        
        # Developer credit
        dev_frame = ttk.Frame(frm)
        dev_frame.grid(row=6, column=0, columnspan=2, pady=(10, 0))
        
        ttk.Label(dev_frame, text="Developed by ").pack(side=tk.LEFT)
        
        link_label = ttk.Label(dev_frame, text="@j0rd1s3rr4n0", foreground="blue", cursor="hand2")
        link_label.pack(side=tk.LEFT)
        link_label.bind("<Button-1>", lambda e: webbrowser.open("https://github.com/j0rd1s3rr4n0"))
        
        # Efecto hover para el enlace
        def on_enter(e):
            link_label.config(foreground="darkblue")
        def on_leave(e):
            link_label.config(foreground="blue")
        
        link_label.bind("<Enter>", on_enter)
        link_label.bind("<Leave>", on_leave)
    def validate_date(self, event):
        widget = event.widget
        selected = widget.get_date()
        if selected > datetime.date.today():
            messagebox.showerror("Fecha inválida", "La fecha no puede ser mayor que hoy.")
            widget.set_date(datetime.date.today())

    def _add_placeholder(self, entry, placeholder):
        entry.insert(0, placeholder)
        entry.config(foreground='gray')
        def on_focus_in(event):
            if entry.get() == placeholder:
                entry.delete(0, tk.END)
                entry.config(foreground='black')
        def on_focus_out(event):
            if not entry.get():
                entry.insert(0, placeholder)
                entry.config(foreground='gray')
        entry.bind('<FocusIn>', on_focus_in)
        entry.bind('<FocusOut>', on_focus_out)
    def validate_dni(self, text):
        return len(text) <= 9 and text[:-1].isdigit() if text else True
    def validate_dni(self, text):
        """Valida formato y letra de DNI/NIE."""
        text = text.strip().upper()
        import re
        # NIE reemplaza letra inicial
        if re.match(r'^[XYZ]\d{7}[A-Z]$', text):
            mapping = {'X':'0','Y':'1','Z':'2'}
            text = mapping[text[0]] + text[1:]
        if not re.match(r'^\d{8}[A-Z]$', text):
            messagebox.showerror("DNI Inválido", "El DNI debe tener 8 dígitos y una letra calculada correctamente.")
            return False
        number = int(text[:8])
        letter = text[8]
        valid_letters = "TRWAGMYFPDXBNJZSQVHLCKE"
        if valid_letters[number % 23] != letter:
            messagebox.showerror("DNI Inválido", "La letra del DNI no corresponde con los números ingresados.")
            return False
        return True
    def on_start(self):
        num = self.entry_num.get().strip()
        placeholder = '+34123456789'
        if not num or num == placeholder or not num.startswith('+') or not num[1:].isdigit():
            messagebox.showwarning("Número inválido", "El número de WhatsApp es obligatorio y debe estar en formato internacional, p.ej. +34123456789.")
            return
        dni = self.entry_dni.get().strip().upper()
        if not self.validate_dni(dni):
            return
        fecha_ex = self.date_exam.get()
        fecha_nac = self.date_birth.get()
        permiso = self.combo_perm.get().strip()

        if not num or not dni or not permiso:
            messagebox.showwarning("Campos incompletos", "Por favor rellena todos los campos obligatorios.")
            return

        self.btn_start.config(state=tk.DISABLED)
        threading.Thread(target=self.run_bot, args=(num, dni, fecha_ex, fecha_nac, permiso), daemon=True).start()

    def run_bot(self, num, dni, fecha_ex, fecha_nac, permiso):
        contador = 0
        enviado = False

        while contador < 69120 or enviado == True:
            try:
                bot = DGTWhatsAppBot(num, dni, fecha_ex, fecha_nac, permiso)
                enviado = bot.consultar_nota()
                if enviado:
                    bot.intro()
                    bot.enviar_whatsapp()
                bot.cerrar()
                contador += 1
                messagebox.showinfo("Éxito", "Proceso completado correctamente.")
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                self.btn_start.config(state=tk.NORMAL)
            print(f"🔁 Ciclo {contador} completado. Reiniciando en 5 minutos...")
            tt.sleep(300)  # Esperar un 5 minutos

if __name__ == '__main__':
    app = DGTApp()
    app.mainloop()

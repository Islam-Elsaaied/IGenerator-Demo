from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox
from pathlib import Path
import sys
import qrcode

def resource_path(relative_path: str) -> Path:
    base_dir = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base_dir / relative_path

# Window building
root = Tk()
root.title("I QR")
icon_file = resource_path("assets/app.ico")
if icon_file.exists():
    root.iconbitmap(default=str(icon_file))
root.geometry("520x480")
style = ttk.Style(root)

frm = ttk.Frame(root, padding = 10)
frm.place(relx=0.5, rely=0.5, anchor=CENTER)




def saveQr(data):
    if not data:
        messagebox.showwarning("Missing data", "Enter data before generating a QR code.")
        return

    path = filedialog.asksaveasfilename(
        parent=root,
        title="Save QR code",
        defaultextension=".png",
        filetypes=[("PNG image", "*.png")],
    )
    if not path:
        return

    try:
        qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_H)
        qr.add_data(data)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(path, format="PNG")
    except OSError as error:
        messagebox.showerror("Could not save QR code", str(error), parent=root)
        return

    messagebox.showinfo("QR code saved", "The QR code image was saved successfully.", parent=root)

# Making a QR code with text data 
def dataQr():
    frm.place_forget()
    frm1 = ttk.Frame(root, padding = 10)
    frm1.place(relx=0.5, rely=0.5, anchor="center")
    ttk.Label(frm1, text="Data").grid(row=0, column=1)
    ENTRY1 = ttk.Entry(frm1, width=70)
    ENTRY1.grid(row=1,column=1)
    ENTRY1.focus()
    def generateQR():
        data = ENTRY1.get()
        saveQr(data)
    ttk.Button(frm1, text="Generate", command=generateQR).grid(row=1,column=2)
    def endTask():
        frm1.destroy()
        frm.place(relx=0.5, rely=0.5, anchor="center")
    ttk.Button(frm1,text = "Back", command=endTask).grid(row=2, column=1)
# Making a QR code for website    
def websiteQr():
    frm.place_forget()
    frm1 = ttk.Frame(root, padding = 10)
    frm1.place(relx=0.5, rely=0.5, anchor= "center")
    ttk.Label(frm1, text="Website URL").grid(row=0, column=0)
    ENTRY1 = ttk.Entry(frm1, width=70)
    ENTRY1.grid(row=1,column=0)
    ENTRY1.focus()
    def generateQR():
        data = ENTRY1.get()
        saveQr(data)
    ttk.Button(frm1, text="Generate", command=generateQR).grid(row=1,column=1)
    def endTask():
        frm1.destroy()
        frm.place(relx=0.5, rely=0.5, anchor="center")

    ttk.Button(frm1,text = "Back", command=endTask).grid(row=2, column=0)
    


# Main Menu
ttk.Label(frm , width= 80, text="Qr Code Generator").grid(row=0,column=0, pady= 30)
ttk.Button(frm, width= 80, text="Data QR code", command=dataQr).grid(row=1, column=0)
ttk.Button(frm, width= 80, text = "Website QR Code", command=websiteQr).grid(row=2,column=0)
ttk.Button(frm, width= 80, text="Exit", command=root.destroy).grid(row=3, column=0)
root.mainloop()


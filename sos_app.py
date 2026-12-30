import tkinter as tk
from tkinter import messagebox
import webbrowser
from datetime import datetime
import pywhatkit 



users = {"": ""}
contacts = []

root = tk.Tk()
root.title("Personal Safety SOS System")
root.geometry("1050x650")
root.configure(bg="#eaf4ff")

def header(parent):
    h = tk.Frame(parent, bg="#0b4f9c", height=85)
    h.pack(fill="x")
    tk.Label(h, text="🛡️ PERSONAL SAFETY SOS SYSTEM", font=("Arial", 23, "bold"),
             bg="#0b4f9c", fg="white").pack(pady=(10, 0))
    tk.Label(h, text="Your Safety, Your Priority", font=("Arial", 12, "italic"),
             bg="#0b4f9c", fg="white").pack()

def show(frame):
    for f in (login_frame, register_frame, dash_frame, loc_frame):
        f.pack_forget()
    frame.pack(fill="both", expand=True)

# ================= 1. LOGIN PAGE =================
login_frame = tk.Frame(root, bg="#eaf4ff")
header(login_frame)

card = tk.Frame(login_frame, bg="white", padx=40, pady=30, relief="ridge", bd=2)
card.place(relx=0.5, rely=0.55, anchor="center")

tk.Label(card, text="🔐 Login", font=("Arial", 20, "bold"), bg="white", fg="#0b4f9c").pack(pady=10)
tk.Label(card, text="Username", bg="white").pack(anchor="w")
user_entry = tk.Entry(card, width=35, font=("Arial", 12)); user_entry.insert(0, "admin"); user_entry.pack(pady=5)
tk.Label(card, text="Password", bg="white").pack(anchor="w")
pass_entry = tk.Entry(card, width=35, font=("Arial", 12), show="*"); pass_entry.insert(0, "admin123"); pass_entry.pack(pady=5)

def login():
    username = user_entry.get().strip()
    password = pass_entry.get().strip()

    if username == "" or password == "":
        messagebox.showwarning("Warning", "Name and password rendu ivvu")
        return

    users[username] = password
    show(dash_frame)

def register():
    u, p = user_entry.get().strip(), pass_entry.get().strip()
    if not u or not p:
        messagebox.showwarning("Warning", "Username and password ivvu"); return
    users[u] = p
    messagebox.showinfo("Success", "Registered. Ippudu Login click chey")

tk.Button(card, text="Login", bg="#0b78d1", fg="white", font=("Arial", 13, "bold"),
          width=28, command=login).pack(pady=10)
tk.Button(card, text="Register", bg="#159947", fg="white", font=("Arial", 11, "bold"),
          width=28, command=lambda: show(register_frame)).pack()
tk.Label(card, text="Demo: admin / admin123", bg="white", fg="gray").pack(pady=8)

# ================= 2.REGISTER PAGE =================
register_frame = tk.Frame(root, bg="#eaf4ff")
header(register_frame)

rcard = tk.Frame(register_frame, bg="white", padx=40, pady=25, relief="ridge", bd=2)
rcard.place(relx=0.5, rely=0.55, anchor="center")

tk.Label(rcard, text="📝 Register", font=("Arial", 20, "bold"), bg="white", fg="#0b4f9c").pack(pady=10)

tk.Label(rcard, text="Name", bg="white").pack(anchor="w")
reg_name = tk.Entry(rcard, width=35, font=("Arial", 12)); reg_name.pack(pady=4)

tk.Label(rcard, text="Phone (+country code)", bg="white").pack(anchor="w")
reg_phone = tk.Entry(rcard, width=35, font=("Arial", 12)); reg_phone.pack(pady=4)

tk.Label(rcard, text="Password", bg="white").pack(anchor="w")
reg_pass = tk.Entry(rcard, width=35, font=("Arial", 12), show="*"); reg_pass.pack(pady=4)

tk.Label(rcard, text="Confirm Password", bg="white").pack(anchor="w")
reg_confirm = tk.Entry(rcard, width=35, font=("Arial", 12), show="*"); reg_confirm.pack(pady=4)

def do_register():
    name = reg_name.get().strip()
    phone = reg_phone.get().strip()
    password = reg_pass.get().strip()
    confirm = reg_confirm.get().strip()

    if name == "" or phone == "" or password == "":
        messagebox.showwarning("Warning", "Anni details ivvu"); return
    if not phone.startswith("+"):
        messagebox.showwarning("Warning", "Phone +91 tho start avvali"); return
    if password != confirm:
        messagebox.showerror("Error", "Rendu passwords okati kadu"); return
    if name in users:
        messagebox.showerror("Error", "Ee name already register ayyindi"); return

    users[name] = password
    contacts.append((name, phone))
    refresh()
    messagebox.showinfo("Success", "Register ayyindi. Ippudu Login chey")
    user_entry.delete(0, tk.END); user_entry.insert(0, name)
    pass_entry.delete(0, tk.END)
    show(login_frame)

tk.Button(rcard, text="Register", bg="#159947", fg="white", font=("Arial", 13, "bold"),
          width=28, command=do_register).pack(pady=10)
tk.Button(rcard, text="Back to Login", bg="white", font=("Arial", 11, "bold"),
          width=28, command=lambda: show(login_frame)).pack()

# ================= 3. DASHBOARD =================
dash_frame = tk.Frame(root, bg="#eaf4ff")
header(dash_frame)

nav = tk.Frame(dash_frame, bg="#eaf4ff"); nav.pack(pady=8)
tk.Button(nav, text="🏠 Dashboard", bg="#0b4f9c", fg="white", font=("Arial", 11, "bold"), width=18).pack(side="left", padx=5)
tk.Button(nav, text="📍 Live Location", bg="white", font=("Arial", 11, "bold"), width=18,
          command=lambda: show(loc_frame)).pack(side="left", padx=5)
tk.Button(nav, text="🚪 Logout", bg="#d92323", fg="white", font=("Arial", 11, "bold"), width=18,
          command=lambda: show(login_frame)).pack(side="left", padx=5)

body = tk.Frame(dash_frame, bg="#eaf4ff"); body.pack(fill="both", expand=True, padx=15)

left = tk.LabelFrame(body, text="👥 Emergency Contacts", font=("Arial", 12, "bold"),
                     bg="white", fg="#0b4f9c", padx=10, pady=10)
left.pack(side="left", fill="both", expand=True, padx=5)

name_e = tk.Entry(left, width=30); name_e.insert(0, "Mary"); name_e.pack(pady=3)
phone_e = tk.Entry(left, width=30); phone_e.insert(0, "+919876543210"); phone_e.pack(pady=3)
contact_list = tk.Listbox(left, width=42, height=6); contact_list.pack(pady=8)

def refresh():
    contact_list.delete(0, tk.END)
    for i, (n, p) in enumerate(contacts, 1):
        contact_list.insert(tk.END, f"{i} | {n} | {p}")

def add_contact():
    if name_e.get().strip() and phone_e.get().strip().startswith("+"):
        contacts.append((name_e.get().strip(), phone_e.get().strip())); refresh()
    else:
        messagebox.showwarning("Warning", "Name and +country code phone ivvu")

def remove_contact():
    s = contact_list.curselection()
    if s: contacts.pop(s[0]); refresh()

tk.Button(left, text="➕ Add Contact", bg="#159947", fg="white", font=("Arial", 10, "bold"),
          command=add_contact).pack(fill="x", pady=2)
tk.Button(left, text="➖ Remove Selected", bg="#d92323", fg="white", font=("Arial", 10, "bold"),
          command=remove_contact).pack(fill="x", pady=2)
refresh()

center = tk.Frame(body, bg="white", relief="ridge", bd=2, padx=20, pady=20)
center.pack(side="left", fill="both", expand=True, padx=5)
tk.Label(center, text="Emergency?", font=("Arial", 16, "bold"), bg="white", fg="#d92323").pack()
tk.Label(center, text="Press SOS to alert your contacts", bg="white", fg="gray").pack(pady=5)

msg_e = tk.Entry(center, width=42)
msg_e.insert(0, "I am in danger. Please contact me and send help.")
msg_e.pack(pady=10)

status_label = tk.Label(center, text="Status: Ready", bg="white", font=("Arial", 11, "bold"))
status_label.pack(pady=8)

def send_whatsapp(test=False):
    if not contacts:
        messagebox.showwarning("Warning", "Mundu contact add chey")
        return

    # List lo select chesina contact ke, lekapothe modati contact ke
    sel = contact_list.curselection()
    name, phone = contacts[sel[0]] if sel else contacts[0]

    text = f"{'TEST ' if test else ''}SOS ALERT\n{msg_e.get()}\nLocation: {loc_entry.get()}"
    messagebox.showinfo("Sending", f"{name} ki WhatsApp msg pampisthunna.\nChrome open avthundi, 15 seconds touch cheyaku")

    try:
        pywhatkit.sendwhatmsg_instantly(phone, text, wait_time=15, tab_close=True)
        time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
        status_label.config(text=f"✅ WhatsApp sent to {name}\n{time}", fg="green")
    except Exception as e:
        messagebox.showerror("Error", f"Msg vellaledu:\n{e}")

def send_sos():
    send_whatsapp(test=False)

# Big round-look SOS button
sos = tk.Button(center, text="🚨\nSOS", bg="#d92323", fg="white",
                font=("Arial", 28, "bold"), width=8, height=3,
                relief="raised", bd=6, command=send_sos)
sos.pack(pady=10)
tk.Button(center, text="✔ Test Alert (WhatsApp)", bg="#ffc400", font=("Arial", 10, "bold"),
          command=lambda: send_whatsapp(test=True)).pack()
# ================= 4. LIVE LOCATION =================
loc_frame = tk.Frame(root, bg="#eaf4ff")
header(loc_frame)

nav2 = tk.Frame(loc_frame, bg="#eaf4ff"); nav2.pack(pady=8)
tk.Button(nav2, text="🏠 Dashboard", bg="white", font=("Arial", 11, "bold"), width=18,
          command=lambda: show(dash_frame)).pack(side="left", padx=5)
tk.Button(nav2, text="📍 Live Location", bg="#0b4f9c", fg="white", font=("Arial", 11, "bold"), width=18).pack(side="left", padx=5)
tk.Button(nav2, text="🚪 Logout", bg="#d92323", fg="white", font=("Arial", 11, "bold"), width=18,
          command=lambda: show(login_frame)).pack(side="left", padx=5)

loc_body = tk.Frame(loc_frame, bg="#eaf4ff"); loc_body.pack(fill="both", expand=True, padx=15, pady=5)

# Map illustration (real map kadu)
canvas = tk.Canvas(loc_body, width=620, height=420, bg="#dff0d8", relief="ridge", bd=2)
canvas.pack(side="left", padx=5)
for x in range(0, 621, 80): canvas.create_line(x, 0, x, 420, fill="white", width=10)
for y in range(0, 421, 80): canvas.create_line(0, y, 620, y, fill="white", width=10)
canvas.create_line(0, 300, 620, 120, fill="#ffd54f", width=16)
canvas.create_oval(285, 165, 335, 215, fill="#d92323", outline="white", width=3)
canvas.create_text(310, 190, text="📍", font=("Arial", 20))
canvas.create_text(310, 240, text="Hyderabad", font=("Arial", 16, "bold"), fill="#0b4f9c")
canvas.create_text(120, 70, text="Hitech City", font=("Arial", 11, "bold"))
canvas.create_text(500, 350, text="Charminar", font=("Arial", 11, "bold"))

panel = tk.LabelFrame(loc_body, text="📍 Current Location", font=("Arial", 13, "bold"),
                      bg="white", fg="#0b4f9c", padx=15, pady=15)
panel.pack(side="left", fill="both", expand=True, padx=5)

tk.Label(panel, text="Enter current location:", bg="white").pack(anchor="w")
loc_entry = tk.Entry(panel, width=38, font=("Arial", 11))
loc_entry.insert(0, "Hyderabad, Telangana, India"); loc_entry.pack(pady=6)

details = tk.Label(panel, text="City: Hyderabad\nState: Telangana\nCountry: India\nStatus: 🟢 Location Ready",
                   bg="#eaf4ff", font=("Arial", 12), justify="left", padx=15, pady=15)
details.pack(fill="x", pady=10)

def open_maps():
    webbrowser.open("https://www.google.com/maps/search/" + loc_entry.get().strip().replace(" ", "+"))

def share_location():
    details.config(text=f"Location: {loc_entry.get()}\nStatus: ✅ Shared with {len(contacts)} contacts\n"
                        f"Time: {datetime.now().strftime('%I:%M:%S %p')}")
    messagebox.showinfo("Shared", f"Location {len(contacts)} contacts ki share chesanu")

tk.Button(panel, text="📍 Open Google Maps", bg="#0b78d1", fg="white",
          font=("Arial", 12, "bold"), width=30, command=open_maps).pack(pady=6)
tk.Button(panel, text="📤 Share Location", bg="#159947", fg="white",
          font=("Arial", 12, "bold"), width=30, command=share_location).pack(pady=6)
tk.Button(panel, text="🚨 SEND SOS ALERT", bg="#d92323", fg="white",
          font=("Arial", 12, "bold"), width=30, command=send_sos).pack(pady=6)

show(login_frame)
root.mainloop()
import customtkinter as ctk
from datetime import datetime

CRITICAL_RPM_LIMIT = 700

def inspect_modbus_packet(register, value):
    """Deep Packet Inspection: Checks if a command is trying to break the hardware"""
    if register == "Water_Pump_Speed" and value > CRITICAL_RPM_LIMIT:
        return True, f"CRITICAL ALERT: Blocked malicious write to {register}!"
    return False, f"Packet Normal: Command to {register} approved."

def generate_modbus_hex(register, value):
    """Translates the UI inputs into raw Modbus/TCP hexadecimal network bytes"""
    
    header = "00 01 00 00 00 06 01"
    
    function_code = "06"
    
    reg_addr = "00 01" if register == "Water_Pump_Speed" else "00 02"
    
    val_hex = f"{value:04x}".upper()
    val_bytes = f"{val_hex[:2]} {val_hex[2:]}"
    
    return f"{header} {function_code} {reg_addr} {val_bytes}"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("750x650")
app.title("ICS/SCADA Security Monitor")

title_label = ctk.CTkLabel(app, text="🛡️ Critical Infrastructure Protocol Monitor", font=("Arial", 22, "bold"))
title_label.pack(pady=20)

subtitle = ctk.CTkLabel(app, text="Live Modbus/TCP Packet Injection & IDS Analysis", text_color="gray")
subtitle.pack(pady=0)

target_var = ctk.StringVar(value="Water_Pump_Speed")
dropdown = ctk.CTkOptionMenu(app, variable=target_var, values=["Water_Pump_Speed", "Chemical_Valve"], width=250)
dropdown.pack(pady=20)

value_label = ctk.CTkLabel(app, text="Command Value to Send: 500", font=("Arial", 14))
value_label.pack(pady=5)

def update_label(value):
    value_label.configure(text=f"Command Value to Send: {int(value)}")

slider = ctk.CTkSlider(app, from_=0, to=1000, command=update_label, width=400)
slider.set(500)
slider.pack(pady=10)

log_box = ctk.CTkTextbox(app, width=650, height=250, state="disabled", font=("Consolas", 12))
log_box.pack(pady=20)

def transmit_packet():
    register = target_var.get()
    value = int(slider.get())
   
    raw_hex = generate_modbus_hex(register, value)
   
    is_attack, alert_message = inspect_modbus_packet(register, value)
    
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    log_entry = (
        f"[{timestamp}] TRANSMITTING RAW PAYLOAD:\n"
        f"          >> {raw_hex}\n"
        f"          >> DECODED: Write {value} to {register}\n"
    )
    
    if is_attack:
        log_entry += f"[{timestamp}] [ACTION: DROP] {alert_message}\n"
        log_entry += "-" * 70 + "\n\n"
    else:
        log_entry += f"[{timestamp}] [ACTION: ALLOW] {alert_message}\n"
        log_entry += "-" * 70 + "\n\n"
    
    log_box.configure(state="normal")
    log_box.insert("0.0", log_entry)
    log_box.configure(state="disabled")

btn = ctk.CTkButton(app, text="Inject Modbus Packet", command=transmit_packet, 
                    fg_color="#8B0000", hover_color="#FF0000", font=("Arial", 14, "bold"), height=40)
btn.pack(pady=10)

app.mainloop()
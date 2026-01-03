import tkinter as tk
from tkinter import ttk

from mamdani_controller import run_mamdani
from sugeno_controller import run_sugeno
from adaptive_controller import adaptive_control

def run_simulation():
    temp = float(temp_entry.get())
    hum = float(hum_entry.get())
    plant = plant_var.get()
    stage_name = stage_var.get()

    stage_map = {
        "Seedling": 2,
        "Vegetative": 5,
        "Flowering": 8
    }
    stage_value = stage_map[stage_name]

    mam_power, mam_mist = run_mamdani(temp, hum, stage_value)
    sug_power, sug_mist = run_sugeno(temp, hum, stage_value)

    adap_power, adap_mist = adaptive_control(
        temp, hum, stage_value, plant.lower(), stage_name.lower()
    )

    mamdani_output.set(f"Power: {mam_power:.2f}  |  Misting: {mam_mist:.2f}")
    sugeno_output.set(f"Power: {sug_power:.2f}  |  Misting: {sug_mist:.2f}")
    adaptive_output.set(f"Power: {adap_power:.2f}  |  Misting: {adap_mist:.2f}")

# Main window
root = tk.Tk()
root.title("Smart Greenhouse Fuzzy Control Simulator")
root.geometry("500x420")

# Input frame
frame = ttk.Frame(root, padding=15)
frame.pack(fill="both", expand=True)

ttk.Label(frame, text="Temperature (°C)").pack()
temp_entry = ttk.Entry(frame)
temp_entry.pack()
temp_entry.insert(0, "28")

ttk.Label(frame, text="Humidity (%)").pack()
hum_entry = ttk.Entry(frame)
hum_entry.pack()
hum_entry.insert(0, "65")

ttk.Label(frame, text="Plant Type").pack()
plant_var = tk.StringVar(value="Chili")
plant_menu = ttk.Combobox(frame, textvariable=plant_var, state="readonly")
plant_menu["values"] = ("Chili", "Basil", "Mint")
plant_menu.pack()

ttk.Label(frame, text="Growth Stage").pack()
stage_var = tk.StringVar(value="Vegetative")
stage_menu = ttk.Combobox(frame, textvariable=stage_var, state="readonly")
stage_menu["values"] = ("Seedling", "Vegetative", "Flowering")
stage_menu.pack()

ttk.Button(frame, text="Run Simulation", command=run_simulation).pack(pady=10)

# Output section
ttk.Label(frame, text="Mamdani Controller Output").pack()
mamdani_output = tk.StringVar()
ttk.Label(frame, textvariable=mamdani_output).pack()

ttk.Label(frame, text="Sugeno Controller Output").pack()
sugeno_output = tk.StringVar()
ttk.Label(frame, textvariable=sugeno_output).pack()

ttk.Label(frame, text="Adaptive Controller Output").pack()
adaptive_output = tk.StringVar()
ttk.Label(frame, textvariable=adaptive_output).pack()

root.mainloop()

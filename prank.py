import random
import threading
import time
import tkinter as tk
import ctypes
import keyboard


def hide_cursor():
    while ctypes.windll.user32.ShowCursor(False) >= 0:
        pass  # keep decrementing until cursor actually hides

def show_cursor():
    while ctypes.windll.user32.ShowCursor(True) < 0:
        pass  # increment until cursor shows

# ============================================================
# DISCLAIMER WINDOW
# ============================================================
def show_disclaimer(next_callback):
    d = tk.Tk()
    d.title("Simulation Notice")
    d.geometry("500x300")
    d.resizable(False, False)

    tk.Label(
        d,
        text="THIS IS A SIMULATION",
        font=("Segoe UI", 20, "bold"),
        fg="red"
    ).pack(pady=20)

    tk.Label(
        d,
        text=(
            "Nothing shown in this program is real.\n"
            "No system files are accessed, deleted, or modified.\n"
            "All alerts, warnings, CMD output, and errors are simulated."
        ),
        font=("Segoe UI", 11),
        justify="center"
    ).pack(pady=10)

    tk.Button(
        d,
        text="Continue",
        font=("Segoe UI", 12),
        command=lambda: (d.destroy(), next_callback())
    ).pack(pady=20)

    d.mainloop()


# ============================================================
# Popup Spam
# ============================================================
def popup_spam_window(duration=3):
    popups = []

    def spawn():
        w = tk.Toplevel()
        w.title("Your device is fucked")
        w.geometry("220x120+{}+{}".format(
            random.randint(0, 800),
            random.randint(0, 500)
        ))
        tk.Label(w, text="Womp womp", fg="red").pack(pady=10)
        tk.Button(w, text="OK", command=w.destroy).pack()
        popups.append(w)

    end_time = time.time() + duration
    while time.time() < end_time:
        spawn()
        time.sleep(0.1)

    for w in popups:
        try:
            w.destroy()
        except:
            pass


# ============================================================
# Updated BSOD (info below frown + QR code placeholder)
# ============================================================
def bsod(root):
    bs = tk.Toplevel(root)
    bs.attributes("-fullscreen", True)
    bs.configure(bg="#0078D7")
    bs.config(cursor="none")
    keyboard.block_key('windows')


    frame = tk.Frame(bs, bg="#0078D7")
    frame.pack(expand=True, fill="both", padx=100, pady=100)

    # sad face
    tk.Label(
        frame,
        text=":(",
        font=("Segoe UI", 120),
        fg="white",
        bg="#0078D7"
    ).pack(anchor="nw")

    # info below the frown
    msg = (
        "Your PC ran into an issue and needs to restart.\n"
        "We’re just collecting some diagnostic info.\n\n"
        "0% complete\n\n"
        "Stop Code: WINDOWS_PROCESS_FAILURE\n\n"
        "--- Diagnostics Report ---\n"
        "System Module  : sim_engine.dll\n"
        "Fault Module   : kernel.sys\n"
        "Error Code     : SIM_THREAD_INTERRUPT\n"
        "Additional Info: None"
    )

    tk.Label(
        frame,
        text=msg,
        font=("Segoe UI", 22),
        fg="white",
        justify="left",
        bg="#0078D7"
    ).pack(anchor="nw", pady=20)

    # ============================================================
    # Fake Restart → Popup → BSOD
    # ============================================================


def fake_restart(root):
    threading.Thread(target=lambda: (
        popup_spam_window(duration=3),
        bsod(root)
    ), daemon=True).start()


# ============================================================
# CMD Popup
# ============================================================
def open_cmd_popup():
    cmd = tk.Toplevel()
    cmd.title("Command Prompt")
    cmd.geometry("720x420")
    cmd.configure(bg="black")

    text = tk.Text(
        cmd,
        bg="black",
        fg="white",
        font=("Consolas", 11),
        borderwidth=0,
        highlightthickness=0,
        insertbackground="white"
    )
    text.pack(fill="both", expand=True)

    intro = [
        "Microsoft Windows [Version 10.0.19045.4412]\n",
        "(c) Microsoft Corporation. All rights reserved.\n\n",
        "C:\\Users\\User>"
    ]

    for line in intro:
        text.insert("end", line)
        text.update()
        time.sleep(0.05)

    time.sleep(0.3)
    text.insert("end", " dir\n")
    text.insert("end", " Volume in drive C has no label.\n")
    text.insert("end", " Directory of C:\\Users\\User\n\n")
    text.insert("end", " File Not Found\n\n")
    text.insert("end", "C:\\Users\\User> scan /deep /clean\n\n")
    text.update()

    def scroll_logs():
        logs = [
            "Analyzing system32 directory...",
            "Scanning svchost.exe...",
            "Cleaning registry entries...",
            "Access Denied: C:\\Windows\\System32\\config.sys",
            "Reading kernel data...",
            "Checking bootloader integrity...",
            "Scanning memory blocks...",
            "Warning: unsigned process detected",
            "Attempting repair...",
        ]
        while True:
            text.insert("end", "C:\\Windows\\System32> " + random.choice(logs) + "\n")
            text.see("end")
            time.sleep(random.uniform(0.25, 0.45))

    threading.Thread(target=scroll_logs, daemon=True).start()


# ============================================================
# Main Virus Alert Window
# ============================================================
def virus_alert():
    show_cursor()
    root = tk.Tk()
    root.title("Windows Security Alert")
    root.geometry("480x330")
    root.resizable(False, False)

    tk.Label(
        root, text="Virus Detected!",
        font=("Segoe UI", 20, "bold"), fg="red"
    ).pack(pady=15)

    tk.Label(
        root,
        font=("Segoe UI", 9),
        fg="black"
    ).pack()

    content = tk.Frame(root)
    content.pack()

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=20)

    allow_btn = tk.Button(btn_frame, text="Allow", width=14, font=("Segoe UI", 11))
    dont_btn = tk.Button(btn_frame, text="Don't Allow", width=14, font=("Segoe UI", 11))
    allow_btn.grid(row=0, column=0, padx=10)
    dont_btn.grid(row=0, column=1, padx=10)

    progress_frame = tk.Frame(content, width=360, height=26, bg="#c0c0c0")
    bar = tk.Frame(progress_frame, bg="#4caf50", width=0, height=26)
    bar.pack(side="left")

    progress_label = tk.Label(content, text="", font=("Segoe UI", 11))
    eta_label = tk.Label(content, text="", font=("Segoe UI", 9))

    def scan():
        progress = 0
        eta = 20

        while progress < 99:
            time.sleep(0.1)
            progress += random.choice([1, 2, 3])
            progress = min(progress, 99)

            if progress < 97:
                eta = max(eta - 1, 1)

            bar.config(width=int(progress / 100 * 360))
            progress_label.config(text=f"Removing Virus... {progress}%")
            eta_label.config(text=f"Estimated Time Remaining: {eta} sec")

        progress_label.config(text="Removing Virus... 99%")
        eta_label.config(text="Estimated Time Remaining: Inf sec")

    def on_dont_allow():
        allow_btn.grid_forget()
        dont_btn.grid_forget()
        progress_frame.pack(pady=10)
        progress_label.pack()
        eta_label.pack()
        threading.Thread(target=open_cmd_popup, daemon=True).start()
        threading.Thread(target=scan, daemon=True).start()

    def on_allow():
        allow_btn.grid_forget()
        dont_btn.grid_forget()
        fake_restart(root)

    allow_btn.config(command=on_allow)
    dont_btn.config(command=on_dont_allow)

    root.mainloop()


# ============================================================
# Start program with disclaimer
# ============================================================
virus_alert()

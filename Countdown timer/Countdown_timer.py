import tkinter as tk
from tkinter import ttk, messagebox 
import time
from turtle import width 
import pygame

pygame.mixer.init() # Initialize the mixer module 

class CountdownTimer:
    def __init__(self,root):
        self.root = root
        self.root.title("Countdown Timer")
        self.root.geometry("650x500")
        self.root.minsize(650, 500)
        self.root.resizable(False, False)
        self.root.configure(bg = "#1E1E2E")
        
        self.running = False 
        self.paused = False
        self.remaining = 0
        self.end_time = None
        self.total_time = 0

        self.ringtones = {
            "Classic Bell" : "ringtone1.mp3",
            "Digital Beep" : "ringtone2.mp3",
            "Soft Chime" : "ringtone3.mp3"
        }
        
        self.create_ui()
        self.create_keybinds()
        self.update_clock()
    def create_ui(self):
        title = tk.Label(
            self.root,
            text="⏳ Countdown Timer",
            font=("Segoe UI", 24, "bold"),
            bg="#1E1E2E",
            fg="#89B4FA"
)
        title.pack(pady = 15)

        input_frame = tk.Frame(self.root, bg = "#313244")
        input_frame.pack(pady = 10)
        
        tk.Label(input_frame, text = "Hours", bg="#313244",
    fg="#CDD6F4",
    font=("Segoe UI", 11)).grid(row = 0 , column = 0)
        tk.Label(input_frame, text = "Minutes", bg="#313244",
    fg="#CDD6F4",
    font=("Segoe UI", 11)).grid(row = 0 , column =1)
        tk.Label(input_frame, text = "Seconds", bg="#313244",
    fg="#CDD6F4",
    font=("Segoe UI", 11)).grid(row = 0 , column = 2)

        self.hours = tk.Entry(input_frame, width = 8)
        self.minutes = tk.Entry(input_frame, width = 8)
        self.seconds = tk.Entry(input_frame, width = 8)

        self.hours.grid(row= 1, column = 0 ,padx = 5)
        self.minutes.grid(row= 1, column = 1 ,padx = 5)
        self.seconds.grid(row= 1, column = 2 ,padx = 5)

        ringtone_frame = tk.Frame(self.root,  bg = "#313244")
        ringtone_frame.pack(pady = 10)

        tk.Label(
            ringtone_frame,
            text = "Alarm Sound:",      
            bg="#313244",
            fg="#CDD6F4",
            font=("Segoe UI", 11)
        ).pack(side = tk.LEFT)

        self.selected_ringtone = tk.StringVar()
        self.selected_ringtone.set("Classic Bell")

        ringtone_menu = ttk.Combobox(
            ringtone_frame,
            textvariable= self.selected_ringtone,
            values = list(self.ringtones.keys()),
            state = "readonly",
            width = 19
        )
        ringtone_menu.pack(side = tk.LEFT, padx = 10)

        self.time_label = tk.Label(
            self.root,
            text="00:00:00",
            font=("Consolas", 40, "bold"),
            bg="#1E1E2E",
            fg="#F9E2AF"
            )
        self.time_label.pack(pady = 20)

        self.progress = ttk.Progressbar(
            self.root,
            length = 300,
            mode = "determinate"
        )
        self.progress.pack(pady = 10)
        
        self.clock_label = tk.Label(
        self.root,
        font=("Segoe UI", 10),
        bg="#1E1E2E",
        fg="#CDD6F4",
        justify="right"
            )

        self.clock_label.place(
            relx=0.98,
            rely=0.02,
            anchor="ne"
            )

        button_frame = tk.Frame(self.root,  bg = "#313244")
        button_frame.pack(pady = 15)

        tk.Button(
            button_frame,
            text="▶ Start",
            command= self.start_timer,
            width=12,
            font=("Segoe UI", 10, "bold"),
            bg="#89B4FA",
            fg="#11111B",
            activebackground="#74C7EC",
            relief="flat",
            cursor="hand2"
        ).grid(row = 0, column = 0, padx = 10, pady =10)

        tk.Button(
            button_frame,
            text="⏸ Pause",
            command= self.pause_timer,
            width=12,
            font=("Segoe UI", 10, "bold"),
            bg="#89B4FA",
            fg="#11111B",
            activebackground="#74C7EC",
            relief="flat",
            cursor="hand2"
        ).grid(row = 0, column = 1, padx = 10, pady = 10)

        tk.Button(
            button_frame,
            text="⏵ Resume",
            command= self.resume_timer,
            width=12,
            font=("Segoe UI", 10, "bold"),
            bg="#89B4FA",
            fg="#11111B",
            activebackground="#74C7EC",
            relief="flat",
            cursor="hand2"
        ).grid(row = 0, column = 2, padx = 10, pady = 10)

        tk.Button(
            button_frame,
            text="⟲ Reset",
            command= self.reset_timer,
            width=12,
            font=("Segoe UI", 10, "bold"),
            bg="#89B4FA",
            fg="#11111B",
            activebackground="#74C7EC",
            relief="flat",
            cursor="hand2"
        ).grid(row = 0, column = 3, padx = 10, pady = 10)

    def start_shortcut(self, event= None):
        self.start_timer()
    
    def reset_shortcut(self, event= None):
        self.reset_timer()

    def pause_resume_shortcut(self, event= None):
        if self.running:
            if self.paused:
                self.resume_timer()
            else:
                self.pause_timer()

    def create_keybinds(self):
        self.root.bind("<Return>", self.start_shortcut)
        self.root.bind("<space>", self.pause_resume_shortcut)
        self.root.bind("<Escape>", self.reset_shortcut)
        self.root.bind("<Control-r>", self.reset_shortcut)
        self.root.bind("<Control-s>", self.start_shortcut)

    def start_timer(self):
        if self.running :
            return
    
        try: 
            h = int(self.hours.get() or 0)
            m = int(self.minutes.get() or 0)
            s = int(self.seconds.get() or 0)

            total_seconds = h* 3600 + m *60 + s

            if total_seconds <= 0 :
                raise ValueError
        
            self.total_time = total_seconds
            self.remaining = total_seconds 
            self.end_time = time.time() + total_seconds
            self.running = True
            self.paused = False

            self.update_timer()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid time."
            )

    def update_timer(self):
        print("running =", self.running)
        print("paused =", self.paused)

        print("end_time =", self.end_time)
        print("current =", time.time())
        if not self.running or self.paused : 
            return
    
        self.remaining = max(
            0, # used max to ensure remaining time doesn't go negative
            int(self.end_time - time.time())
        )
        print ("remaining =", self.remaining)

        hrs = self.remaining // 3600
        mins = ( self.remaining % 3600) // 60
        secs = self.remaining % 60

        self.time_label.config(
            text = f" {hrs : 02} : {mins : 02} : {secs : 02}"
        )
        if self.total_time :
            progress_value = (
                (self.total_time - self.remaining)
                / self.total_time
                ) * 100
            self.progress["value"] = progress_value

        if self.remaining <= 0 :
            self.timer_finished()
            return 
    
        self.root.after(200, self.update_timer)# used after method to update the timer every 200 milliseconds
    def pause_timer(self):
        if self.running and not self.paused:
            self.paused = True
            self.pause_start = time.time()

    def resume_timer(self):
        if self.running and self.paused:
            pause_duration = time.time() - self.pause_start
            self.end_time += pause_duration
            self.paused = False
            self.update_timer()

    def reset_timer(self):
        self.running = False
        self.paused = False
        self.remaining = 0
        self.progress["value"] = 0
        self.time_label.config(text = "00:00:00")
        pygame.mixer.music.stop()

    def timer_finished(self):
        self.running = False
        self.progress["value"] = 100
        self.time_label.config(text = "00:00:00")

        ringtone = self.ringtones[
            self.selected_ringtone.get()
        ]

        try : 
            pygame.mixer.music.load(ringtone)
            pygame.mixer.music.play()
        except Exception as e:
            print("Sound Error:", e)
            messagebox.showerror("Sound Error", str(e))

        messagebox.askokcancel(
            "Time's Up!",
            "Countdown finished!\n\n Press OK to stop the alarm."

        )

        pygame.mixer.music.stop()

        
    def update_clock(self):
        current_time = time.strftime(
            "%a, %d %b %Y\n %H:%M:%S"
        )
        self.clock_label.config(text=current_time)
        self.root.after(1000, self.update_clock)

if __name__ == "__main__":
    root = tk.Tk()
    app = CountdownTimer(root)   
    root.mainloop()
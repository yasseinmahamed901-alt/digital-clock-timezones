import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import datetime
import pytz
import json
import os
from pathlib import Path

class DigitalClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Clock - Multiple Time Zones")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Configure style
        self.root.configure(bg="#1e1e1e")
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TFrame", background="#1e1e1e")
        style.configure("TLabel", background="#1e1e1e", foreground="#ffffff")
        style.configure("TButton", background="#2e2e2e", foreground="#ffffff")
        style.configure("TCombobox", fieldbackground="#2e2e2e", background="#2e2e2e", foreground="#ffffff")
        
        # Configuration file
        self.config_file = "config.json"
        self.config = self.load_config()
        
        # Time format (12/24 hour)
        self.time_format = self.config.get("format", "24-hour")
        
        # Timezone list
        self.timezones = self.config.get("timezones", ["UTC", "America/New_York", "Europe/London"])
        self.timezone_frames = {}
        
        # Setup UI
        self.setup_ui()
        self.update_time()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="🌍 Digital Clock - Multiple Time Zones",
            font=("Arial", 18, "bold"),
            bg="#1e1e1e",
            fg="#00ff00"
        )
        title_label.pack(pady=10)
        
        # Scrollable frame for clocks
        canvas = tk.Canvas(main_frame, bg="#1e1e1e", highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create clock displays for each timezone
        self.clock_labels = {}
        for tz in self.timezones:
            self.create_timezone_display(scrollable_frame, tz)
        
        canvas.pack(side="left", fill=tk.BOTH, expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Control panel
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=10)
        
        # Add timezone button
        add_btn = tk.Button(
            control_frame,
            text="➕ Add Timezone",
            command=self.add_timezone,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5,
            relief=tk.RAISED,
            cursor="hand2"
        )
        add_btn.pack(side=tk.LEFT, padx=5)
        
        # Format selector
        format_frame = ttk.Frame(control_frame)
        format_frame.pack(side=tk.LEFT, padx=20)
        
        format_label = tk.Label(
            format_frame,
            text="Format:",
            bg="#1e1e1e",
            fg="#ffffff",
            font=("Arial", 10)
        )
        format_label.pack(side=tk.LEFT, padx=5)
        
        format_combo = ttk.Combobox(
            format_frame,
            values=["12-hour", "24-hour"],
            state="readonly",
            width=12
        )
        format_combo.set(self.time_format)
        format_combo.pack(side=tk.LEFT)
        format_combo.bind("<<ComboboxSelected>>", lambda e: self.change_format(format_combo.get()))
        
        # Info label
        info_label = tk.Label(
            control_frame,
            text="Select a timezone and click Add to add more zones",
            bg="#1e1e1e",
            fg="#888888",
            font=("Arial", 9)
        )
        info_label.pack(side=tk.LEFT, padx=20)
    
    def create_timezone_display(self, parent, tz):
        """Create a display for a specific timezone"""
        frame = tk.Frame(
            parent,
            bg="#2e2e2e",
            relief=tk.RAISED,
            borderwidth=1
        )
        frame.pack(fill=tk.X, pady=8)
        
        # Timezone info frame
        info_frame = tk.Frame(frame, bg="#2e2e2e")
        info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Timezone name
        tz_name_label = tk.Label(
            info_frame,
            text=f"🌍 {tz}",
            font=("Arial", 12, "bold"),
            bg="#2e2e2e",
            fg="#00ff00"
        )
        tz_name_label.pack(side=tk.LEFT, padx=5)
        
        # Remove button
        if tz != "UTC":  # Don't allow removing UTC
            remove_btn = tk.Button(
                info_frame,
                text="❌ Remove",
                command=lambda t=tz: self.remove_timezone(t),
                bg="#f44336",
                fg="white",
                font=("Arial", 9, "bold"),
                padx=5,
                pady=2,
                relief=tk.RAISED,
                cursor="hand2"
            )
            remove_btn.pack(side=tk.RIGHT, padx=5)
        
        # Time label
        time_label = tk.Label(
            frame,
            text="--:--:--",
            font=("Arial", 36, "bold"),
            bg="#2e2e2e",
            fg="#00ff00",
            family="Courier"
        )
        time_label.pack(pady=10)
        
        self.clock_labels[tz] = time_label
        self.timezone_frames[tz] = frame
    
    def update_time(self):
        """Update the time for all timezones"""
        for tz in self.timezones:
            if tz in self.clock_labels:
                try:
                    # Get current time in the specified timezone
                    timezone = pytz.timezone(tz)
                    current_time = datetime.datetime.now(timezone)
                    
                    # Format the time
                    if self.time_format == "12-hour":
                        time_str = current_time.strftime("%I:%M:%S %p")
                    else:
                        time_str = current_time.strftime("%H:%M:%S")
                    
                    # Update the label
                    self.clock_labels[tz].config(text=time_str)
                except Exception as e:
                    self.clock_labels[tz].config(text=f"Error: {str(e)}")
        
        # Schedule next update
        self.root.after(1000, self.update_time)
    
    def add_timezone(self):
        """Open dialog to add a new timezone"""
        # Get all available timezones
        all_timezones = pytz.all_timezones
        
        # Create a new window for selection
        add_window = tk.Toplevel(self.root)
        add_window.title("Add Timezone")
        add_window.geometry("400x500")
        add_window.configure(bg="#1e1e1e")
        
        # Title
        title = tk.Label(
            add_window,
            text="Select a Timezone",
            font=("Arial", 14, "bold"),
            bg="#1e1e1e",
            fg="#00ff00"
        )
        title.pack(pady=10)
        
        # Search frame
        search_frame = ttk.Frame(add_window)
        search_frame.pack(fill=tk.X, padx=10, pady=5)
        
        search_label = tk.Label(
            search_frame,
            text="Search:",
            bg="#1e1e1e",
            fg="#ffffff"
        )
        search_label.pack(side=tk.LEFT, padx=5)
        
        search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=search_var)
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        # Listbox
        listbox_frame = ttk.Frame(add_window)
        listbox_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        listbox = tk.Listbox(
            listbox_frame,
            yscrollcommand=scrollbar.set,
            bg="#2e2e2e",
            fg="#ffffff",
            font=("Arial", 10)
        )
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        # Populate listbox
        def update_listbox(*args):
            search_term = search_var.get().lower()
            listbox.delete(0, tk.END)
            for tz in all_timezones:
                if search_term in tz.lower() and tz not in self.timezones:
                    listbox.insert(tk.END, tz)
        
        search_var.trace("w", update_listbox)
        update_listbox()
        
        # Button frame
        button_frame = ttk.Frame(add_window)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        def add_selected():
            selection = listbox.curselection()
            if selection:
                selected_tz = listbox.get(selection[0])
                if selected_tz not in self.timezones:
                    self.timezones.append(selected_tz)
                    self.create_timezone_display(add_window.master, selected_tz)
                    self.save_config()
                    add_window.destroy()
                else:
                    messagebox.showwarning("Already Added", f"{selected_tz} is already in the list.")
            else:
                messagebox.showwarning("Selection Required", "Please select a timezone.")
        
        add_btn = tk.Button(
            button_frame,
            text="✓ Add",
            command=add_selected,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5,
            relief=tk.RAISED,
            cursor="hand2"
        )
        add_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = tk.Button(
            button_frame,
            text="✕ Cancel",
            command=add_window.destroy,
            bg="#f44336",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5,
            relief=tk.RAISED,
            cursor="hand2"
        )
        cancel_btn.pack(side=tk.LEFT, padx=5)
    
    def remove_timezone(self, tz):
        """Remove a timezone from the display"""
        if messagebox.askyesno("Confirm", f"Remove {tz}?"):
            if tz in self.timezones:
                self.timezones.remove(tz)
            if tz in self.timezone_frames:
                self.timezone_frames[tz].destroy()
                del self.timezone_frames[tz]
            if tz in self.clock_labels:
                del self.clock_labels[tz]
            self.save_config()
    
    def change_format(self, new_format):
        """Change time format between 12-hour and 24-hour"""
        self.time_format = new_format
        self.save_config()
    
    def save_config(self):
        """Save configuration to file"""
        config_data = {
            "timezones": self.timezones,
            "format": self.time_format,
            "window_width": self.root.winfo_width(),
            "window_height": self.root.winfo_height()
        }
        try:
            with open(self.config_file, "w") as f:
                json.dump(config_data, f, indent=4)
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def load_config(self):
        """Load configuration from file"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, "r") as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading config: {e}")
        return {}
    
    def on_closing(self):
        """Handle window closing"""
        self.save_config()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = DigitalClockApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()

import tkinter as tk
from tkinter import ttk
from typing import Dict, Callable

class UniversalUnitConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Uniwersal Birlik Öwrüji / Universal Unit Converter")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        self.bg_color = "#f0f0f0"
        self.primary_color = "#2c3e50"
        self.secondary_color = "#3498db"
        self.accent_color = "#e74c3c"
        
        self.root.configure(bg=self.bg_color)
        
        self.setup_conversions()
        
        self.create_widgets()
        
    def setup_conversions(self):
        
        self.length_units = {
            "Metr (m)": 1,
            "Kilometr (km)": 1000,
            "Santimetr (cm)": 0.01,
            "Millimetr (mm)": 0.001,
            "Mil": 1609.34,
            "Ýard": 0.9144,
            "Fut": 0.3048,
            "Dýuým": 0.0254
        }
        
        self.volume_units = {
            "Litr (L)": 1,
            "Millilitr (mL)": 0.001,
            "Kub metr (m³)": 1000,
            "Gallon (ABŞ)": 3.78541,
            "Gallon (UK)": 4.54609,
            "Kub fut": 28.3168,
            "Kub dýuým": 0.0163871
        }
        
        self.temp_units = ["Selsiý (°C)", "Farengeýt (°F)", "Kelwin (K)"]
        
    def convert_temperature(self, value: float, from_unit: str, to_unit: str) -> float:
        """Convert temperature between different units"""
        if from_unit == "Selsiý (°C)":
            celsius = value
        elif from_unit == "Farengeýt (°F)":
            celsius = (value - 32) * 5/9
        elif from_unit == "Kelwin (K)":
            celsius = value - 273.15
        else:
            celsius = value
            
        if to_unit == "Selsiý (°C)":
            return celsius
        elif to_unit == "Farengeýt (°F)":
            return celsius * 9/5 + 32
        elif to_unit == "Kelwin (K)":
            return celsius + 273.15
        else:
            return celsius
    
    def convert_standard(self, value: float, from_unit: str, to_unit: str, 
                         unit_dict: Dict[str, float]) -> float:
        """Convert units using standard conversion (length, volume)"""
        base_value = value * unit_dict[from_unit]
        result = base_value / unit_dict[to_unit]
        return result
    
    def create_widgets(self):
        """Create all UI widgets"""
        
        title_frame = tk.Frame(self.root, bg=self.primary_color, height=80)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="Uniwersal Birlik Öwrüji",
            font=("Helvetica", 24, "bold"),
            bg=self.primary_color,
            fg="white"
        )
        title_label.pack(expand=True)
        
        subtitle = tk.Label(
            title_frame,
            text="Universal Unit Converter",
            font=("Helvetica", 12),
            bg=self.primary_color,
            fg="#ecf0f1"
        )
        subtitle.pack()
        
        
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(padx=30, pady=10, fill=tk.BOTH, expand=True)
        
       
        category_frame = tk.LabelFrame(
            main_frame,
            text="Kategoriýa / Category",
            font=("Helvetica", 12, "bold"),
            bg=self.bg_color,
            fg=self.primary_color,
            padx=15,
            pady=10
        )
        category_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.category_var = tk.StringVar(value="Uzynlyk")
        categories = [
            ("Uzynlyk (Length)", "Uzynlyk"),
            ("Temperatura (Temperature)", "Temperatura"),
            ("Göwrüm (Volume)", "Göwrüm")
        ]
        
        for text, value in categories:
            rb = tk.Radiobutton(
                category_frame,
                text=text,
                variable=self.category_var,
                value=value,
                command=self.update_units,
                font=("Helvetica", 11),
                bg=self.bg_color,
                activebackground=self.bg_color,
                fg=self.primary_color,
                selectcolor=self.secondary_color
            )
            rb.pack(anchor=tk.W, pady=3)
        
       
        convert_frame = tk.LabelFrame(
            main_frame,
            text="Öwrüş / Conversion",
            font=("Helvetica", 12, "bold"),
            bg=self.bg_color,
            fg=self.primary_color,
            padx=15,
            pady=15
        )
        convert_frame.pack(fill=tk.BOTH, expand=True)
        
       
        from_label = tk.Label(
            convert_frame,
            text="Başlangyç / From:",
            font=("Helvetica", 10, "bold"),
            bg=self.bg_color,
            fg=self.primary_color
        )
        from_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        self.from_value = tk.Entry(
            convert_frame,
            font=("Helvetica", 12),
            width=20,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.from_value.grid(row=1, column=0, padx=(0, 10), pady=(0, 10))
        self.from_value.insert(0, "1")
        self.from_value.bind('<KeyRelease>', lambda e: self.perform_conversion())
        
        self.from_unit = ttk.Combobox(
            convert_frame,
            font=("Helvetica", 11),
            width=18,
            state="readonly"
        )
        self.from_unit.grid(row=2, column=0, padx=(0, 10))
        self.from_unit.bind('<<ComboboxSelected>>', lambda e: self.perform_conversion())
        
        
        to_label = tk.Label(
            convert_frame,
            text="Netije / To:",
            font=("Helvetica", 10, "bold"),
            bg=self.bg_color,
            fg=self.primary_color
        )
        to_label.grid(row=0, column=1, sticky=tk.W, pady=(0, 5))
        
        self.to_value = tk.Entry(
            convert_frame,
            font=("Helvetica", 12),
            width=20,
            relief=tk.SOLID,
            borderwidth=1,
            state="readonly"
        )
        self.to_value.grid(row=1, column=1, pady=(0, 10))
        
        self.to_unit = ttk.Combobox(
            convert_frame,
            font=("Helvetica", 11),
            width=18,
            state="readonly"
        )
        self.to_unit.grid(row=2, column=1)
        self.to_unit.bind('<<ComboboxSelected>>', lambda e: self.perform_conversion())
        
       
        convert_btn = tk.Button(
            convert_frame,
            text="Öwür / Convert",
            command=self.perform_conversion,
            font=("Helvetica", 11, "bold"),
            bg=self.secondary_color,
            fg="white",
            activebackground=self.accent_color,
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        convert_btn.grid(row=3, column=0, columnspan=2, pady=20)
        
        
        self.result_label = tk.Label(
            convert_frame,
            text="",
            font=("Helvetica", 11),
            bg=self.bg_color,
            fg=self.accent_color,
            wraplength=500
        )
        self.result_label.grid(row=4, column=0, columnspan=2, pady=(0, 10))
        
       
        self.update_units()
        
    def update_units(self):
        """Update unit dropdowns based on selected category"""
        category = self.category_var.get()
        
        if category == "Uzynlyk":
            units = list(self.length_units.keys())
        elif category == "Temperatura":
            units = self.temp_units
        elif category == "Göwrüm":
            units = list(self.volume_units.keys())
        else:
            units = []
        
        self.from_unit['values'] = units
        self.to_unit['values'] = units
        
        if units:
            self.from_unit.current(0)
            self.to_unit.current(1 if len(units) > 1 else 0)
        
        self.perform_conversion()
    
    def perform_conversion(self):
        """Perform the actual conversion"""
        try:
            value = float(self.from_value.get())
            from_u = self.from_unit.get()
            to_u = self.to_unit.get()
            category = self.category_var.get()
            
            if category == "Uzynlyk":
                result = self.convert_standard(value, from_u, to_u, self.length_units)
            elif category == "Temperatura":
                result = self.convert_temperature(value, from_u, to_u)
            elif category == "Göwrüm":
                result = self.convert_standard(value, from_u, to_u, self.volume_units)
            else:
                result = 0
            
            self.to_value.config(state="normal")
            self.to_value.delete(0, tk.END)
            self.to_value.insert(0, f"{result:.6f}".rstrip('0').rstrip('.'))
            self.to_value.config(state="readonly")
            
            self.result_label.config(
                text=f"{value} {from_u} = {result:.6f} {to_u}".rstrip('0').rstrip('.')
            )
            
        except ValueError:
            self.to_value.config(state="normal")
            self.to_value.delete(0, tk.END)
            self.to_value.config(state="readonly")
            self.result_label.config(text="Nädogry giriş / Invalid input")
        except Exception as e:
            self.result_label.config(text=f"Ýalňyşlyk / Error: {str(e)}")

def main():
    root = tk.Tk()
    app = UniversalUnitConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()
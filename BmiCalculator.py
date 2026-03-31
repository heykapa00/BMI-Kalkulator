import tkinter as tk
from pkgutil import find_loader



def calculate_bmi():
    """
    Fukncja która oblicza bmi na podstawie danych poradzonych przez użytkonika,
    dodaje też opis w jakim przedziale znajduja się dane od użytkownika
    
    :return:
    """
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        bmi = weight / (height * height)
        # result_label.config(text=f"Your BMI: {bmi:.2f}")
        if bmi <= 18.5:
            description = "Niedowaga"
        elif bmi <= 24.9:
            description = "Waga prawidłowa"
        elif bmi <= 29.9:
            description = "Nadwaga"
        elif bmi <= 34.9:
            description = "Otyłość I stopia"
        elif bmi <= 39.9:
            description = "Otyłość II stopnia"
        elif bmi >= 40.0:
            description = "Otyłość III stopnia"
        result_label.config(text=f"Your BMI: {bmi:.2f} ({description})")
    except ValueError:
        result_label.config(text="Please enter valid weight and height.")





# główne okno
window = tk.Tk()
window.title("BMI Calculator")
window.geometry("300x250")

# główne okna do wpisania dancyh (wysokosc, waga, wiek, płeć)
weight_label = tk.Label(window,text="Weight (kg):")
weight_label.pack(padx=10,pady=5,fill=tk.BOTH, expand=True)
weight_entry = tk.Entry(window)
weight_entry.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)


height_label = tk.Label(window, text="Height (m):")
height_label.pack(padx=10,pady=5, fill=tk.BOTH, expand=True)
height_entry = tk.Entry(window)
height_entry.pack(padx=10,pady=5, fill=tk.BOTH, expand=True)

age_label = tk.Label(window,text="Age:")
age_label.pack(padx=10,pady=5,fill=tk.BOTH, expand=True)
age_entry = tk.Entry(window)
age_entry.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)


# przyciski
calculate_button = tk.Button(window, text="Calculate BMI", command=calculate_bmi)
calculate_button.pack(padx=10,pady=5,fill=tk.BOTH, expand=True)

result_label = tk.Label(window,text=" ")
result_label.pack(padx=10,pady=10,fill=tk.BOTH,expand=True)



window.mainloop()

print(calculate_bmi.__doc__)

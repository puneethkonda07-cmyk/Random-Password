import customtkinter as ctk
import random
import string


ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("🔐 Password Generator")
app.geometry("600x600")
app.resizable(False, False)


upper = ctk.BooleanVar(value=True)
lower = ctk.BooleanVar(value=True)
numbers = ctk.BooleanVar(value=True)
symbols = ctk.BooleanVar(value=True)
show_password = ctk.BooleanVar(value=True)

#  Function
def generate_password():
    chars = ""

    if upper.get():
        chars += string.ascii_uppercase
    if lower.get():
        chars += string.ascii_lowercase
    if numbers.get():
        chars += string.digits
    if symbols.get():
        chars += string.punctuation

    if chars == "":
        result.configure(state="normal")
        result.delete(0, "end")
        result.insert(0, "Select at least one option")
        result.configure(state="readonly")
        return

    length = int(slider.get())

    password = "".join(random.choice(chars) for _ in range(length))

    result.configure(state="normal")
    result.delete(0, "end")
    result.insert(0, password)
    result.configure(state="readonly")

    update_strength(password)


def update_strength(password):

    score = 0

    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if len(password) >= 12:
        score += 1

    if score <= 2:
        strength.configure(text="🔴 Weak")
    elif score <= 4:
        strength.configure(text="🟡 Medium")
    else:
        strength.configure(text="🟢 Strong")


def copy_password():
    app.clipboard_clear()
    app.clipboard_append(result.get())


def reset():
    result.configure(state="normal")
    result.delete(0, "end")
    result.configure(state="readonly")
    slider.set(12)
    length_label.configure(text="Length : 12")


def toggle_show():
    if show_password.get():
        result.configure(show="")
    else:
        result.configure(show="*")


def slider_event(value):
    length_label.configure(text=f"Length : {int(value)}")


#  Title 
title = ctk.CTkLabel(
    app,
    text="Random Password Generator",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)


length_label = ctk.CTkLabel(
    app,
    text="Length : 12",
    font=("Arial", 18)
)
length_label.pack()

slider = ctk.CTkSlider(
    app,
    from_=4,
    to=32,
    number_of_steps=28,
    command=slider_event
)
slider.set(12)
slider.pack(pady=10)

# ---------------- Options ----------------
frame = ctk.CTkFrame(app)
frame.pack(pady=15)

ctk.CTkCheckBox(frame, text="Uppercase", variable=upper).grid(row=0, column=0, padx=20, pady=10)
ctk.CTkCheckBox(frame, text="Lowercase", variable=lower).grid(row=0, column=1, padx=20)
ctk.CTkCheckBox(frame, text="Numbers", variable=numbers).grid(row=1, column=0, padx=20)
ctk.CTkCheckBox(frame, text="Symbols", variable=symbols).grid(row=1, column=1)


generate_btn = ctk.CTkButton(
    app,
    text="Generate Password",
    width=250,
    height=45,
    command=generate_password
)
generate_btn.pack(pady=20)


result = ctk.CTkEntry(
    app,
    width=420,
    height=45,
    font=("Consolas", 18),
    state="readonly"
)
result.pack()


show = ctk.CTkCheckBox(
    app,
    text="Show Password",
    variable=show_password,
    command=toggle_show
)
show.select()
show.pack(pady=10)


strength = ctk.CTkLabel(
    app,
    text="Strength : -",
    font=("Arial", 18, "bold")
)
strength.pack(pady=10)


button_frame = ctk.CTkFrame(app)
button_frame.pack(pady=20)

ctk.CTkButton(
    button_frame,
    text="📋 Copy",
    width=120,
    command=copy_password
).grid(row=0, column=0, padx=10)

ctk.CTkButton(
    button_frame,
    text="🔄 Reset",
    width=120,
    fg_color="red",
    command=reset
).grid(row=0, column=1, padx=10)


footer = ctk.CTkLabel(
    app,
    text="Developed with Python & CustomTkinter",
    text_color="gray"
)
footer.pack(side="bottom", pady=15)

app.mainloop()
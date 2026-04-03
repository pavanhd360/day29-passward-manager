from tkinter import *
from tkinter import messagebox
from random import choice, randint,shuffle
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']



    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers

    shuffle(password_list)

    password = "".join(password_list)
    pass_input.insert(0,password)
    pyperclip.copy(password)




# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = web_input.get()
    email = user_input.get()
    password = pass_input.get()


    if len(website) == 0 or len(password) == 0 :
        messagebox.showerror(title="oops",message =  "Please enter all required information")
    else:
        is_ok = messagebox.askokcancel(title = website,message = f"These are the details entered:\n Email {email} "
                                                         f"\nPassward:{password} \n Is it ok to save?")
        if is_ok :
            with open("data.txt","a") as data_file:
                data_file.write(f"{website}|{email}|{password}\n")
                web_input.delete(0, END)
                pass_input.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #



window = Tk()
window.title("Passward Manager")
window.config(padx =20,pady =20)

canvas = Canvas(width=200, height=200, bg="white")
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

web_label = Label(window, text="Website:")
web_input = Entry(window, width=35)
user_label = Label(window, text="Email/Username:")
user_input = Entry(window, width=35)
user_input.insert(0,"xyz@gmail.com")
pass_label = Label(window, text="Password:")
pass_input = Entry(window, width=21)
gen_button = Button(text = "Generate Password",command=generate_password)
add_button = Button(window, text="Add:",command=save)
add_input = Entry(window, width=34, )



web_label.grid(row=1, column=0)
web_input.grid(row=1, column=1,columnspan=1)
web_input.focus()
user_label.grid(row=2, column=0)
user_input.grid(row=2, column=1,columnspan=1)
pass_label.grid(row=3, column=0)
pass_input.grid(row=3, column=1)
gen_button.grid(row=3, column=2)
add_button.grid(row=4, column=1,columnspan=2)
add_input.grid(row=4, column=2,columnspan=2)







window.mainloop()
import mysql.connector
import customtkinter as ctk
from CTkListbox import *
import tkinter as tk
from tkinter import ttk
from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
from tktooltip import ToolTip
import re
from datetime import datetime, timedelta
import bcrypt
from PIL import Image
import smtplib
from email.mime.text import MIMEText
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# class for the connection with the database through mySQL
class DBConnector:
    def __init__(self):
        self.__db = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="fla$hcardApp123",
            database="testdb",
            autocommit=True
        )

        # creating the cursor used to access the data in the database
        self.__cursor = self.__db.cursor(buffered=True)

    # getter used to return the database connection
    def get_connection(self):
        return self.__db

    # getter used to return the database cursor
    def get_cursor(self):
        return self.__cursor


# function used to check whether an email is valid
def valid_email(email):

    # email pattern showing the format of an email - (string followed by an @, another string, "." and a final string)
    email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    # using the re library to compare if the email follows the correct format then returning True or False
    if re.match(email_pattern, email):
        return True
    else:
        return False


# function used to check whether an email is valid
def valid_username(username):

    # valid_username set to True first
    valid_username = True

    disallowed_chars = "(){}[]|`¬¦!£$%^&*<>:;#~_-+=,@."

    # if the length of the username is less than 6 or if it contains a special character valid_username = False
    if len(username) < 6:
        valid_username = False
    else:
        for character in disallowed_chars:
            if character in username:
                valid_username = False

    # valid_username is returned
    return valid_username


# function used to check whether a password is valid
def valid_password(password):
    valid_password = False
    special_characters = "(){}[]|`¬¦!£$%^&*<>:;#~_-+=,@."
    lowercase_characters = "abcdefghijklmnopqrstuvwxyz"
    numbers = "1234567890"
    contains_special_character = False
    contains_lowercase_character = False
    contains_uppercase_character = False
    contains_number = False
    long_enough = False

    # loops through every character in the possible special characters and returns True if password contains one
    for character in special_characters:
        if character in password:
            contains_special_character = True

    # if it does not contain a special character then the error message is returned
    if contains_special_character is False:
        return "Password does not contain a special character"

    # loops through every character in the possible lowercase characters and returns True if password contains one
    for char in lowercase_characters:
        if char in password:
            contains_lowercase_character = True

    # if it does not contain a lowercase character then the error message is returned
    if contains_lowercase_character is False:
        return "Password does not contain a lowercase character"

    # loops through every character in the possible uppercase characters and returns True if password contains one
    for character in lowercase_characters.upper():
        if character in password:
            contains_uppercase_character = True

    # if it does not contain an uppercase character then the error message is returned
    if contains_uppercase_character is False:
        return "Password does not contain an uppercase character"

    # loops through every number in the possible numbers and returns True if password contains one
    for number in numbers:
        if number in password:
            contains_number = True

    # if it does not contain a number then the error message is returned
    if contains_number is False:
        return "Password does not contain a number"

    # if the length of the password is greater or equal to 8 then True is returned
    if len(password) >= 8:
        long_enough = True

    # if the password is long enough, then the error message is returned
    if long_enough is False:
        return "Password is not at least 8 characters"

    # checks whether all the conditions are met, if so then valid_password is now True
    if long_enough is True and contains_special_character is True and contains_uppercase_character is True and contains_lowercase_character is True and contains_number is True:
        valid_password = True

    # valid_password is returned
    return valid_password


# function used to check whether a username is already associated to an account
def username_exists(username):
    # database object created to access the database
    db = DBConnector()
    username_exists = False

    # all the records which contain the given username are selected
    db.get_cursor().execute("SELECT * FROM users WHERE username = %s", (username,))
    result = db.get_cursor().fetchone()

    # if a record is actually returned, this means that the username already exists
    if result is not None:
        username_exists = True

    # username_exists is returned
    return username_exists


# function used to check whether an email is already associated to an account
def email_exists(email):
    # database object created to access the database
    db = DBConnector()
    email_exists = False

    # all the records which contain the given email are selected
    db.get_cursor().execute("SELECT * FROM users WHERE email = %s", (email,))
    result = db.get_cursor().fetchone()

    # if a record is actually returned, this means that the email already exists
    if result is not None:
        email_exists = True

    # email_exist is returned
    return email_exists


# function used to hash a given password
def hash_password(password):
    # the password is converted to byte format first
    password = password.encode("utf-8")

    # the bcrypt library is used to hash the password
    hashed_password = bcrypt.hashpw(password, bcrypt.gensalt())

    # hashed_password is returned
    return hashed_password

# class used to store all the data of an active user
class User:
    def __init__(self, user_id, firstname, lastname, username, hashed_password, email, daily_flashcard_limit, last_login):
        # attributes initialised
        self.__user_id = user_id
        self.__firstname = firstname
        self.__lastname = lastname
        self.__username = username
        self.__hashed_password = hashed_password
        self.__email = email
        self.__daily_flashcard_limit = daily_flashcard_limit
        self.__last_login = last_login

    # getter used to return the user's id
    def get_user_id(self):
        return self.__user_id

    # getter used to return the user's first name
    def get_first_name(self):
        return self.__firstname

    # getter used to return the user's last name
    def get_last_name(self):
        return self.__lastname

    # getter used to return the user's username
    def get_username(self):
        return self.__username

    # getter used to return the user's hashed password
    def get_hashed_password(self):
        return self.__hashed_password

    # getter used to return the user's email
    def get_email(self):
        return self.__email

    # getter used to return the user's daily flashcard limit
    def get_daily_flashcard_limit(self):
        return self.__daily_flashcard_limit

    # getter used to return the user's last login
    def get_last_login(self):
        return self.__last_login

    # setter used to change the user's first name
    def set_first_name(self, new_first_name):
        self.__firstname = new_first_name

    # setter used to change the user's last name
    def set_last_name(self, new_last_name):
        self.__lastname = new_last_name

    # setter used to change the user's username
    def set_username(self, new_username):
        self.__username = new_username

    # setter used to change the user's hashed password
    def set_hashed_password(self, new_hashed_password):
        self.__hashed_password = new_hashed_password

    # setter used to change the user's email
    def set_email(self, new_email):
        self.__email = new_email

    # setter used to change the user's daily flashcard limit
    def set_daily_flashcard_limit(self, new_limit):
        self.__daily_flashcard_limit = new_limit

    # setter used to change the user's last login
    def set_last_login(self, new_last_login):
        self.__last_login = new_last_login


# class used to store a list of a user's decks and the widget which displays them
class Decks:
    def __init__(self, deck_list, deck_names_list):
        # attributes initialised
        self.deck_list = deck_list
        self.deck_names_list = deck_names_list

    # getter used to return the current state of the widget
    def get_deck_list(self):
        return self.deck_list

    # getter used to return the list of decks a user has
    def get_deck_names_list(self):
        return self.deck_names_list

# class used to store a list of a deck's sets and the widget which displays them
class Sets:
    def __init__(self, set_list, set_names_list):
        # attributes initialised
        self.set_list = set_list
        self.set_names_list = set_names_list

    # getter used to return the current state of the widget
    def get_set_list(self):
        return self.set_list

    # getter used to return the list of sets a deck and a user has
    def get_set_names_list(self):
        return self.set_names_list


# class used for the login and sign up logic which inherits from the DBConnector class to manipulate the database
class LoginWindow(DBConnector):
    def __init__(self):
        super().__init__()

        # window is initialised using CustomTkinter
        self.login_window = ctk.CTk()
        self.login_window.title("Login")

        self.frame_index = 0
        self.user = None

        # login and sign up frames are created
        self.login_frame = ctk.CTkFrame(master=self.login_window, width=550, height=700)
        self.login_frame.pack(side="right")

        self.signup_frame = ctk.CTkFrame(master=self.login_window, width=550, height=700)
        self.signup_frame.pack(side="right")

        # list is used to store the frames to allow quick switching
        self.frameList = [self.login_frame, self.signup_frame]
        self.frameList[1].forget()

        # methods used to add required widgets for the user interface
        self.set_dimensions()
        self.create_labels()
        self.create_entries()
        self.create_buttons()
        self.create_check_box()
        self.create_images()

        # ensures the login window carries on displaying
        self.login_window.mainloop()

    def set_dimensions(self):
        # sets up the dimensions of the window
        window_width = 1000
        window_height = 700

        # ensures that the window is near the centre of the screen
        x = (self.login_window.winfo_screenwidth() // 2) - (window_width // 2) + 55
        y = (self.login_window.winfo_screenheight() // 2) - (window_height // 2) - 35
        self.login_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.login_window.resizable(False, False)

    def create_images(self):
        # loads and manipulates image so that it can be used for the user interface
        window_width = 450
        window_height = 700
        background_image = ctk.CTkImage(Image.open("bg3.jpg"), size=(window_width, window_height))
        background_image_label = ctk.CTkLabel(self.login_window, image=background_image, text="")
        background_image_label.pack(side="left")

    def create_labels(self):
        # necessary labels created and placed
        welcome_label = ctk.CTkLabel(master=self.login_frame, text="Welcome Back!", font=("Inter ExtraBold", 28))
        welcome_label.place(x=80, y=80)
        sign_in_label = ctk.CTkLabel(master=self.login_frame, text="Sign in to your account", font=("Inter", 18))
        sign_in_label.place(x=82, y=120)
        sign_up_question_label = ctk.CTkLabel(master=self.login_frame, text="Don't have an account?",
                                              font=("Inter", 12))
        sign_up_question_label.place(x=82, y=170)
        comment_label = ctk.CTkLabel(master=self.login_frame, text="Please enter your details to login:",
                                     font=("Inter", 12))
        comment_label.place(x=82, y=255)

        create_account_label = ctk.CTkLabel(master=self.signup_frame, text="Create An Account",
                                            font=("Inter ExtraBold", 28))
        create_account_label.place(x=80, y=25)
        comment2_label = ctk.CTkLabel(master=self.signup_frame, text="It's quick and easy!", font=("Inter", 18))
        comment2_label.place(x=82, y=65)
        login_question_label = ctk.CTkLabel(master=self.signup_frame, text="Already have an account?",
                                            font=("Inter", 12))
        login_question_label.place(x=82, y=105)
        comment3_label = ctk.CTkLabel(master=self.signup_frame, text="Please enter your details to make your account:",
                                      font=("Inter", 12))
        comment3_label.place(x=82, y=150)

    def create_buttons(self):
        # creates the relevant login buttons and places them to the login frame
        login_button = ctk.CTkButton(master=self.login_frame, width=400, height=45, text="Log in", command=self.login)
        login_button.place(x=80, y=450)

        sign_up_page_button = ctk.CTkButton(master=self.login_frame, width=0, height=0, text="Sign up",
                                          font=("Inter", 12, "underline"), fg_color="transparent",
                                          text_color=("black", "white"), command=self.change_window)
        sign_up_page_button.place(x=221, y=173)

        forget_password_button = ctk.CTkButton(master=self.login_frame, width=0, height=0, text="Forgot your password?",
                                               font=("Inter", 12, "underline"), fg_color="transparent",
                                               text_color=("black", "white"), command=self.open_forgot_password_window)
        forget_password_button.place(x=340, y=410)

        # creates the relevant sign-up buttons and places them to the sign-up frame
        login_page_button = ctk.CTkButton(master=self.signup_frame, width=0, height=0, text="Login",
                                        font=("Inter", 12, "underline"), fg_color="transparent",
                                        text_color=("black", "white"), command=self.change_window)
        login_page_button.place(x=230, y=108)

        sign_up_button = ctk.CTkButton(master=self.signup_frame, width=400, height=45, text="Sign Up",
                                       command=self.signup)
        sign_up_button.place(x=80, y=525)

    def create_entries(self):
        # creates the relevant login entries and places them to the login frame
        self.__login_username_entry = ctk.CTkEntry(master=self.login_frame, width=400, height=35,
                                                   placeholder_text="Username or Email")
        self.__login_username_entry.place(x=80, y=300)
        self.__login_password_entry = ctk.CTkEntry(master=self.login_frame, width=400, height=35,
                                                   placeholder_text="Password",
                                                   show="*")
        self.__login_password_entry.place(x=80, y=360)

        # creates the relevant sign-up entries and places them to the sign-up frame
        self.__first_name_entry = ctk.CTkEntry(master=self.signup_frame, width=196, height=35,
                                               placeholder_text="First Name")
        self.__first_name_entry.place(x=80, y=195)
        self.__last_name_entry = ctk.CTkEntry(master=self.signup_frame, width=196, height=35,
                                              placeholder_text="Last Name")
        self.__last_name_entry.place(x=285, y=195)
        self.__email_entry = ctk.CTkEntry(master=self.signup_frame, width=400, height=35, placeholder_text="Email")
        self.__email_entry.place(x=80, y=255)
        self.__username_entry = ctk.CTkEntry(master=self.signup_frame, width=400, height=35,
                                             placeholder_text="Username")
        self.__username_entry.place(x=80, y=315)
        ToolTip(self.__username_entry, delay=0,
                msg="Username must be at least 6 characters and cannot contain special characters")
        self.__password_entry = ctk.CTkEntry(master=self.signup_frame, width=400, height=35,
                                             placeholder_text="Password",
                                             show="*")
        self.__password_entry.place(x=80, y=375)
        ToolTip(self.__password_entry, delay=0,
                msg="Password must be at least 8 characters long and must have at least 1 of the following: uppercase character, lowercase character, special character and number")
        self.__confirm_password_entry = ctk.CTkEntry(master=self.signup_frame, width=400, height=35,
                                                     placeholder_text="Confirm Password", show="*")
        self.__confirm_password_entry.place(x=80, y=435)

    def create_check_box(self):
        # creates the checkbox and places it
        show_password_check_box = ctk.CTkCheckBox(master=self.signup_frame, text="Show password",
                                                  command=self.show_and_hide_password)
        show_password_check_box.place(x=80, y=485)

        show_password_check_box = ctk.CTkCheckBox(master=self.login_frame, text="Show password",
                                                  command=self.show_and_hide_password)
        show_password_check_box.place(x=80, y=410)

    def show_and_hide_password(self):
        # adds the logic to the checkbox
        if self.__password_entry.cget("show") == "*":
            self.__password_entry.configure(show="")
        else:
            self.__password_entry.configure(show="*")

        if self.__login_password_entry.cget("show") == "*":
            self.__login_password_entry.configure(show="")
        else:
            self.__login_password_entry.configure(show="*")

    def change_window(self):
        # switches the frames when a specific button is clicked
        if self.frame_index == 0:
            self.login_frame.forget()
            self.signup_frame.pack(side="right")
            self.frame_index = 1
        else:
            self.signup_frame.forget()
            self.login_frame.pack(side="right")
            self.frame_index = 0

    # method to login when user clicks the login button
    def login(self):
        # user's input is stored in a variable
        username = self.__login_username_entry.get()
        password = self.__login_password_entry.get()
        isEmail = False

        # date and time of creation is taken
        date_and_time_login = datetime.now()
        formatted_date_and_time_login = date_and_time_login.strftime("%Y-%m-%d %H:%M:%S")

        # check if the credentials the user entered match a record in the database
        if "@" in username:
            isEmail = True

        # if the user does not enter both inputs an error message is displayed
        if username == "" or password == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            # if the input is an email then the database is queried using the email ortherwise it is queried using the username
            if isEmail is True:
                self.get_cursor().execute("SELECT * FROM users WHERE email = %s", (username,))
            else:
                self.get_cursor().execute("SELECT * FROM users WHERE username = %s", (username,))

            result = self.get_cursor().fetchone()

            # if there is an account associated to the given email/username then proceed with checking the password
            if result is not None:
                # if the input was an email then the password associated to the email is queried otherwise the password associated to the username is queried
                if isEmail is True:
                    self.get_cursor().execute("SELECT hashed_password FROM users WHERE email = %s", (username,))
                else:
                    self.get_cursor().execute("SELECT hashed_password FROM users WHERE username = %s", (username,))

                # inputted password is hashed so that it can be compared to the hashed password stored in the database
                hashed_password = self.get_cursor().fetchone()
                hashed_password = hashed_password[0]
                hashed_password = hashed_password.encode("utf-8")
                byte_password = password.encode("utf-8")

                # if the inputted password matches the hashed password stored in the database then access is granted
                if bcrypt.checkpw(byte_password, hashed_password) is True:
                    messagebox.showinfo("Success", "Logged in successfully")

                    # last login is updated
                    if isEmail is True:
                        self.get_cursor().execute("UPDATE users SET last_login = %s WHERE email = %s",
                                                  (formatted_date_and_time_login, username))
                    else:
                        self.get_cursor().execute("UPDATE users SET last_login = %s WHERE username = %s",
                                                  (formatted_date_and_time_login, username))

                    # a user object is created for the active user
                    self.create_user_obj(username)
                    self.login_window.withdraw()
                    self.login_window.destroy()
                else:
                    # error message is displayed if the username or password is invalid
                    messagebox.showerror("Error", "Invalid username or password")
            else:
                # error message is displayed if the username or password is invalid
                messagebox.showerror("Error", "Invalid username or password")

    def create_user_obj(self, username_or_email):
        # this is used to create an object to store the details of the logged-in user (active user)
        if "@" in username_or_email:
            self.get_cursor().execute("SELECT user_id, firstname, lastname, username, hashed_password, email, daily_flashcard_limit, last_login FROM users WHERE email = %s", (username_or_email,))
        else:
            self.get_cursor().execute("SELECT user_id, firstname, lastname, username, hashed_password, email, daily_flashcard_limit, last_login FROM users WHERE username = %s", (username_or_email,))

        result = self.get_cursor().fetchone()
        user_id = result[0]
        firstname = result[1]
        lastname = result[2]
        username = result[3]
        hashed_password = result[4]
        email = result[5]
        daily_flashcard_limit = result[6]
        last_login = result[7]

        self.user_obj = User(user_id, firstname, lastname, username, hashed_password, email, daily_flashcard_limit, last_login)

    # getter used to return the user object
    def get_user_obj(self):
        return self.user_obj

    def signup(self):
        first_name = self.__first_name_entry.get()
        last_name = self.__last_name_entry.get()
        email = self.__email_entry.get()
        username = self.__username_entry.get()
        password = self.__password_entry.get()
        confirm_password = self.__confirm_password_entry.get()
        date_and_time_created = datetime.now()
        formatted_date_and_time_created = date_and_time_created.strftime("%Y-%m-%d %H:%M:%S")

        # validation functions are being used to check the user's inputs
        if first_name == "" or last_name == "" or email == "" or username == "" or password == "" or confirm_password == "":
            messagebox.showerror("Error", "All fields are required")
        elif valid_email(email) is False:
            messagebox.showerror("Error", "Invalid email")
        elif email_exists(email) is True:
            messagebox.showerror("Error", "An account already has this email associated to it")
        elif valid_username(username) is False:
            messagebox.showerror("Error",
                                 "Username must be 6 or more characters and must not contain special characters")
        elif username_exists(username) is True:
            messagebox.showerror("Error", "This username has already been taken")
        elif valid_password(password) is not True:
            error_message = valid_password(password)
            messagebox.showerror("Error", error_message)
        elif password != confirm_password:
            messagebox.showerror("Error", "Password does not match Confirm Password")
        else:
            # once the validation check is carried out account is added to the data database
            messagebox.showinfo("Success", "Account successfully created")
            sql_query = "INSERT INTO users (firstname, lastname, username, hashed_password, email, created, last_login) VALUES (%s,%s,%s,%s,%s,%s,%s)"
            values = (
            first_name, last_name, username, hash_password(password), email, formatted_date_and_time_created,
            formatted_date_and_time_created)
            self.get_cursor().execute(sql_query, values)
            self.clear_all_entries()
            self.change_window()

    # method used to clear all the entries in the widget
    def clear_all_entries(self):
        self.__first_name_entry.delete(0, END)
        self.__last_name_entry.delete(0, END)
        self.__email_entry.delete(0, END)
        self.__username_entry.delete(0, END)
        self.__password_entry.delete(0, END)
        self.__confirm_password_entry.delete(0, END)

    # method to dynamically use an object by creating an object during execution to open the forgot password window
    def open_forgot_password_window(self):
        forgot_password_window = ForgotPasswordWindow()


# class for the email verification window inheriting from the DBConnector class to manipulate the database
class VerificationWindow(DBConnector):
    def __init__(self, email):
        super().__init__()

        # window is initialised using CustomTkinter
        self.verification_window = ctk.CTk()
        self.verification_window.title("Forgot Password")
        self.frame_index = 0
        self.__email = email

        # frames created
        self.frame2 = ctk.CTkFrame(master=self.verification_window, width=450, height=300)
        self.frame2.pack()

        # methods to create user interface
        self.set_dimensions()
        self.create_labels()
        self.create_entries()
        self.create_buttons()

        # random security code is generated
        self.__security_code = random.randint(100000, 1000000)

        # code inputted by the user is stored
        self.__code = self.__code_entry.get()

        # email content is initialsed
        sender_email = "flashcardapp99@gmail.com"
        receiver_email = self.__email
        subject = "Verify your email address"
        body = f"Your security code: {self.__security_code}"
        self.__epassword = "binpyzccunwugtnj"

        # method called to send email to user
        self.send_email(sender_email, receiver_email, subject, body, self.__epassword)

        self.verification_window.mainloop()

    def set_dimensions(self):
        # sets up dimensions of the window
        window_width = 450
        window_height = 300

        # ensures the window is near the centre of the screen
        x = (self.verification_window.winfo_screenwidth() // 2) - (window_width // 2) + 150
        y = (self.verification_window.winfo_screenheight() // 2) - (window_height // 2) - 15
        self.verification_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.verification_window.resizable(False, False)

    def create_labels(self):
        # labels are created and placed
        check_email = ctk.CTkLabel(master=self.frame2, text="Check Your Email", font=("Inter ExtraBold", 28))
        check_email.place(x=105, y=40)
        code_message = ctk.CTkLabel(master=self.frame2,
                                    text="A code has now been sent to your email, type it in below",
                                    font=("Inter", 14))
        code_message.place(x=30, y=80)

    def create_entries(self):
        # entries are created and placed
        self.__code_entry = ctk.CTkEntry(master=self.frame2, width=350, height=40,
                                         placeholder_text="Please enter the code you received")
        self.__code_entry.place(x=60, y=140)

    def create_buttons(self):
        # buttons are created and placed
        proceed_button = ctk.CTkButton(master=self.frame2, text="Proceed", width=100, command=self.proceed)
        proceed_button.place(x=210, y=250)

        cancel_button = ctk.CTkButton(master=self.frame2, text="Cancel", width=100, command=self.cancel)
        cancel_button.place(x=325, y=250)

    # method to check if the user has entered the correct security code
    def verify(self):
        valid_email = False
        if self.__code == str(self.__security_code):
            messagebox.showinfo("Success", "Correct security code")
            valid_email = True
        else:
            messagebox.showerror("Error", "Incorrect security code")
            self.verification_window.deiconify()

        return valid_email

    # method used to close the window once the process is complete
    def proceed(self):
        self.verification_window.destroy()

    # method used to email the correct email address
    def send_email(self, sender, receiver, subject, body, password):
        message = MIMEText(body)
        message['Subject'] = subject
        message['From'] = sender
        message['To'] = receiver
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp_server:
            smtp_server.login(sender, password)
            smtp_server.sendmail(sender, receiver, message.as_string())
        messagebox.showinfo("Success", "Email sent")

    # method used to close window if the user wants to stop the process
    def cancel(self):
        self.verification_window.destroy()

# class used for the forgot password window which inherits from DBConnector
class ForgotPasswordWindow(DBConnector):
    def __init__(self):
        super().__init__()

        # window is initialised using CustomTkinter
        self.forgot_password_window = ctk.CTk()
        self.forgot_password_window.title("Forgot Password")

        # frames are created
        self.frame_index = 0

        self.frame = ctk.CTkFrame(master=self.forgot_password_window, width=450, height=300)
        self.frame.pack()

        self.frame2 = ctk.CTkFrame(master=self.forgot_password_window, width=450, height=300)
        self.frame2.pack()

        self.frame3 = ctk.CTkFrame(master=self.forgot_password_window, width=450, height=300)
        self.frame3.pack()

        self.frameList = [self.frame, self.frame2, self.frame3]
        self.frameList[1].forget()
        self.frameList[2].forget()

        # methods to create the UI
        self.set_dimensions()
        self.create_labels()
        self.create_entries()
        self.create_buttons()

        self.forgot_password_window.mainloop()

    def set_dimensions(self):
        # sets up the dimensions of the window
        window_width = 450
        window_height = 300

        # ensures that the window is near the centre of the screen
        x = (self.forgot_password_window.winfo_screenwidth() // 2) - (window_width // 2) + 150
        y = (self.forgot_password_window.winfo_screenheight() // 2) - (window_height // 2) - 15
        self.forgot_password_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.forgot_password_window.resizable(False, False)

    def create_images(self):
        # loads and manipulates image so that it can be used for the user interface
        window_width = 600
        window_height = 350
        background_image = ctk.CTkImage(Image.open("bg3.jpg"), size=(window_width, window_height))

        background_image_label = ctk.CTkLabel(self.forgot_password_window, image=background_image, text="")
        background_image_label.pack()

    def create_labels(self):
        # creates the labels and places them for 1st page
        welcome_label = ctk.CTkLabel(master=self.frame, text="Find your Account", font=("Inter ExtraBold", 28))
        welcome_label.place(x=100, y=40)
        sign_in_label = ctk.CTkLabel(master=self.frame, text="Please enter the email address\n you used to create your account\nto search for your account", font=("Inter", 14))
        sign_in_label.place(x=113, y=90)

        # creates the labels and places them for 2nd page
        check_email_label = ctk.CTkLabel(master=self.frame2, text="Check Your Email", font=("Inter ExtraBold", 28))
        check_email_label.place(x=105, y=40)
        code_message_label = ctk.CTkLabel(master=self.frame2,
                                    text="A code has now been sent to your email, type it in below",
                                    font=("Inter", 14))
        code_message_label.place(x=30, y=80)

        # creates the labels and places them for 3rd page
        create_new_password_label = ctk.CTkLabel(master=self.frame3, text="Create your new password",
                                           font=("Inter ExtraBold", 28))
        create_new_password_label.place(x=38, y=40)

    def create_entries(self):
        # creates all the entries and places
        self.__email_entry = ctk.CTkEntry(master=self.frame, width=350, height=40, placeholder_text="Email")
        self.__email_entry.place(x=60, y=160)

        self.__code_entry = ctk.CTkEntry(master=self.frame2, width=350, height=40,
                                         placeholder_text="Please enter the code you received")
        self.__code_entry.place(x=60, y=140)

        self.__password_entry = ctk.CTkEntry(master=self.frame3, width=400, height=35,
                                             placeholder_text="Password",
                                             show="*")
        self.__password_entry.place(x=30, y=110)
        ToolTip(self.__password_entry, delay=0,
                msg="Password must be at least 8 characters long and must have at least 1 of the following: uppercase character, lowercase character, special character and number")
        self.__confirm_password_entry = ctk.CTkEntry(master=self.frame3, width=400, height=35,
                                                     placeholder_text="Confirm Password", show="*")
        self.__confirm_password_entry.place(x=30, y=160)

    def create_buttons(self):
        # creates the buttons and places them
        create_button = ctk.CTkButton(master=self.frame, text="Search", width=100, command=self.search)
        create_button.place(x=210, y=250)

        cancel_button = ctk.CTkButton(master=self.frame, text="Cancel", width=100)
        cancel_button.place(x=325, y=250)

        proceed_button = ctk.CTkButton(master=self.frame2, text="Proceed", width=100, command=self.proceed)
        proceed_button.place(x=210, y=250)

        cancel_button = ctk.CTkButton(master=self.frame2, text="Back", width=100, command=self.change_window)
        cancel_button.place(x=325, y=250)

        confirm_button = ctk.CTkButton(master=self.frame3, text="Confirm", width=100, command=self.confirm)
        confirm_button.place(x=210, y=250)

        cancel_button = ctk.CTkButton(master=self.frame3, text="Back", width=100)
        cancel_button.place(x=325, y=250)

    # method for changing the window
    def change_window(self):
        if self.frame_index == 0:
            self.frame.forget()
            self.frame2.pack()
            self.frame_index = 1
        else:
            self.frame2.forget()
            self.frame.pack()
            self.frame_index = 0

    def open_password_window(self):
        self.frame.forget()
        self.frame2.forget()
        self.frame3.pack()

    # method for sending an email if the email inputted is associated to an account
    def search(self):
        self.__security_code = random.randint(100000, 1000000)
        sender_email = "flashcardapp99@gmail.com"
        receiver_email = self.__email_entry.get()
        subject = "Verify your email address"
        body = f"Your security code: {self.__security_code}"
        self.__epassword = "binpyzccunwugtnj"

        if receiver_email != "":
            self.get_cursor().execute("SELECT * FROM users WHERE email = %s", (receiver_email,))
            result = self.get_cursor().fetchone()
            if result is None:
                messagebox.showerror("Error", "Email has not been found")
                self.forgot_password_window.deiconify()
            else:
                self.send_email(sender_email, receiver_email, subject, body, self.__epassword)
            self.change_window()
        else:
            messagebox.showerror("Error", "Email cannot be empty")
            self.forgot_password_window.deiconify()

    # method for proceeding to the password change if the security code is correct
    def proceed(self):
        code = self.__code_entry.get()

        if code == str(self.__security_code):
            messagebox.showinfo("Success", "Correct security code")
            self.forgot_password_window.deiconify()
            self.open_password_window()
        else:
            messagebox.showerror("Error", "Incorrect security code")
            self.forgot_password_window.deiconify()

    # method for the logic when the user clicks confirm
    def confirm(self):
        email = self.__email_entry.get()
        password = self.__password_entry.get()
        confirm_password = self.__confirm_password_entry.get()
        if valid_password(password) is not True:
            error_message = valid_password(password)
            messagebox.showerror("Error", error_message)
        elif password != confirm_password:
            messagebox.showerror("Error", "Password does not match Confirm Password")
        else:
            hashed_password = hash_password(password)
            self.get_cursor().execute("UPDATE users SET hashed_password = %s WHERE email = %s",
                                      (hashed_password, email))
            messagebox.showinfo("Success", "Password has been changed")
            self.forgot_password_window.destroy()

    # method for sending an email to the user
    def send_email(self, sender, receiver, subject, body, password):
        try:
            message = MIMEText(body)
            message['Subject'] = subject
            message['From'] = sender
            message['To'] = receiver
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp_server:
                smtp_server.login(sender, password)
                smtp_server.sendmail(sender, receiver, message.as_string())
            messagebox.showinfo("Success", "Email sent")
            self.forgot_password_window.deiconify()
        except:
            messagebox.showerror("Error", "Unable to send email")
            self.forgot_password_window.deiconify()


# class used to represent the create deck window - Inherits from DBConnector
class CreateDeckWindow(DBConnector):
    def __init__(self, deck_obj, logged_in_user):
        super().__init__()

        self.create_deck_window = ctk.CTk()
        self.create_deck_window.title("Create Deck")

        # uses the user object and decks list as attributes
        self.deck_name_entry = None
        self.deck_obj = deck_obj
        self.logged_in_user = logged_in_user

        # methods for the UI
        self.set_dimensions()
        self.create_label()
        self.create_entry()
        self.create_buttons()

        self.create_deck_window.mainloop()

    def set_dimensions(self):
        # sets up the dimensions of the window
        window_width = 400
        window_height = 110

        # ensures the window is near the centre of the screen
        x = (self.create_deck_window.winfo_screenwidth() // 2) - (window_width // 2) + 20
        y = (self.create_deck_window.winfo_screenheight() // 2) - (window_height // 2) - 25
        self.create_deck_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.create_deck_window.resizable(False, False)

    def create_label(self):
        # creates all the labels and places them,
        new_deck_name_label = ctk.CTkLabel(master=self.create_deck_window, text="New Deck Name:")
        new_deck_name_label.place(x=20, y=5)

    def create_entry(self):
        # creates all the entries and places them
        self.deck_name_entry = ctk.CTkEntry(master=self.create_deck_window, width=350)
        self.deck_name_entry.place(x=20, y=35)

    def create_buttons(self):
        # creates all the buttons and places them
        create_button = ctk.CTkButton(master=self.create_deck_window, text="Create", width=50, command=self.create_deck)
        create_button.place(x=260, y=75)

        cancel_button = ctk.CTkButton(master=self.create_deck_window, text="Cancel", width=50)
        cancel_button.place(x=316, y=75)

    # method for creating the deck
    def create_deck(self):
        deck_name_entry = self.deck_name_entry.get()
        deck_name_entry = str(deck_name_entry)

        date_and_time_created = datetime.now()
        formatted_date_and_time_created = date_and_time_created.strftime("%Y-%m-%d %H:%M:%S")

        # checks if the deck name already exists. If so, then error is displayed
        if deck_name_entry in self.deck_obj.get_deck_names_list():
            messagebox.showerror("Error", "You already have a deck with that name")
            self.create_deck_window.deiconify()
            # checks if the user has not entered a deck name and displays error
        elif deck_name_entry.strip() == "":
            messagebox.showerror("Error", "Deck name cannot be empty")
            self.create_deck_window.deiconify()
        else:
            # if all the checks are passed, the database is accessed and a new deck record is created
            self.get_cursor().execute(
                "INSERT INTO decks (name, created, last_modified, user_id) VALUES (%s, %s, %s, %s)", (
                self.deck_name_entry.get(), formatted_date_and_time_created, formatted_date_and_time_created,
                self.logged_in_user.get_user_id()))
            self.deck_obj.get_deck_list().insert(self.deck_obj.get_deck_list().size(), deck_name_entry)
            self.deck_obj.get_deck_names_list().append(deck_name_entry)
            # window is closed after creating the deck
            self.create_deck_window.destroy()

    # method for closing the window when the user clicks cancel
    def cancel(self):
        self.create_deck_window.destroy()


# class representing the create set window - inherits from DBConnector
class CreateSetWindow(DBConnector):
    def __init__(self, set_obj, deck_id):
        super().__init__()

        self.create_set_window = ctk.CTk()
        self.create_set_window.title("Create Set")

        # uses the set object and deck id as attributes
        self.set_name_entry = None
        self.set_obj = set_obj
        self.deck_id = deck_id

        # methods for the UI
        self.set_dimensions()
        self.create_label()
        self.create_entry()
        self.create_buttons()

        self.create_set_window.mainloop()

    def set_dimensions(self):
        # sets up the dimensions for the window
        window_width = 400
        window_height = 110

        # ensures the window is near the centre of the screen
        x = (self.create_set_window.winfo_screenwidth() // 2) - (window_width // 2) + 20
        y = (self.create_set_window.winfo_screenheight() // 2) - (window_height // 2) - 25
        self.create_set_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.create_set_window.resizable(False, False)

    def create_label(self):
        # creates the labels and places them
        new_deck_name_label = ctk.CTkLabel(master=self.create_set_window, text="New Set Name:")
        new_deck_name_label.place(x=20, y=5)

    def create_entry(self):
        # creates the entries and places them
        self.set_name_entry = ctk.CTkEntry(master=self.create_set_window, width=350)
        self.set_name_entry.place(x=20, y=35)

    def create_buttons(self):
        # creates the buttons and places them
        create_button = ctk.CTkButton(master=self.create_set_window, text="Create", width=50, command=self.create_set)
        create_button.place(x=260, y=75)

        cancel_button = ctk.CTkButton(master=self.create_set_window, text="Cancel", width=50)
        cancel_button.place(x=316, y=75)

    # method for creating a set
    def create_set(self):
        set_name_entry = self.set_name_entry.get()
        set_name_entry = str(set_name_entry)

        date_and_time_created = datetime.now()
        formatted_date_and_time_created = date_and_time_created.strftime("%Y-%m-%d %H:%M:%S")

        # checks if the set name inputted already exists and displays an error message
        if set_name_entry in self.set_obj.get_set_names_list():
            messagebox.showerror("Error", "You already have a set with that name")
            self.create_set_window.deiconify()
        # checks if the set name inputted is empty and displays an error message
        elif set_name_entry.strip() == "":
            messagebox.showerror("Error", "Set name cannot be empty")
            self.create_set_window.deiconify()
        else:
            # if all the checks are passed then it accesses the database and creates a new set record
            self.get_cursor().execute(
                "INSERT INTO sets (name, created, last_modified, deck_id) VALUES (%s, %s, %s, %s)", (
                self.set_name_entry.get(), formatted_date_and_time_created, formatted_date_and_time_created,
                self.deck_id))
            self.set_obj.get_set_list().insert(self.set_obj.get_set_list().size(), set_name_entry)
            self.set_obj.get_set_names_list().append(set_name_entry)
            # closes the window when the set is created
            self.create_set_window.destroy()

    # method for closing the window if the user clicks cancel
    def cancel(self):
        self.create_set_window.destroy()


# class for editing a deck's name, inherits database connection from DBConnector
class EditDeckWindow(DBConnector):
    def __init__(self, deck_obj, logged_in_user):
        super().__init__()

        # setting up the main window for the edit deck interface
        self.edit_deck_window = ctk.CTk()
        self.edit_deck_window.title("Edit Deck")  # window title

        # initialising variables to store deck information and user context
        self.deck_name_entry = None  # will hold the text entry widget for new deck name
        self.deck_obj = deck_obj  # reference to the deck object being edited
        self.old_deck_name = str(self.deck_obj.get_deck_list().get())  # current name of the deck
        self.logged_in_user = logged_in_user  # user who is logged in and editing the deck

        # setup UI components
        self.set_dimensions()  # set window size and position
        self.create_label()  # create label for new deck name entry
        self.create_entry(self.old_deck_name)  # create text entry field pre-filled with old deck name
        self.create_buttons()  # create confirm and cancel buttons

        self.edit_deck_window.mainloop()  # start the GUI event loop

    def set_dimensions(self):
        # calculate window size and position for centering on screen
        window_width = 400
        window_height = 110
        x = (self.edit_deck_window.winfo_screenwidth() // 2) - (window_width // 2) + 20
        y = (self.edit_deck_window.winfo_screenheight() // 2) - (window_height // 2) - 25
        self.edit_deck_window.geometry(f"{window_width}x{window_height}+{x}+{y}")  # apply size and position
        self.edit_deck_window.resizable(False, False)  # disable resizing

    def create_label(self):
        # create and place a label in the window
        new_deck_name_label = ctk.CTkLabel(master=self.edit_deck_window, text="New Deck Name:")
        new_deck_name_label.place(x=20, y=5)

    def create_entry(self, old_deck_name):
        # create and place a text entry field for new deck name, pre-filled with old deck name
        self.deck_name_entry = ctk.CTkEntry(master=self.edit_deck_window, width=350)
        self.deck_name_entry.place(x=20, y=35)
        self.deck_name_entry.insert(0, old_deck_name)  # pre-fill with old deck name

    def create_buttons(self):
        # create and place confirm and cancel buttons, with their respective callback methods
        confirm_button = ctk.CTkButton(master=self.edit_deck_window, text="Confirm", width=50, command=self.confirm)
        confirm_button.place(x=250, y=75)

        cancel_button = ctk.CTkButton(master=self.edit_deck_window, text="Cancel", width=50, command=self.cancel)
        cancel_button.place(x=316, y=75)

    def confirm(self):
        # called when the confirm button is pressed
        new_deck_name = str(self.deck_name_entry.get())  # get new deck name from entry

        if new_deck_name in self.deck_obj.get_deck_names_list():  # check if new name already exists
            messagebox.showerror("Error", f"You already have a deck named '{new_deck_name}'")  # show error message
        else:
            # update deck name in database
            self.get_cursor().execute("UPDATE decks SET name = %s WHERE name = %s AND user_id = %s",
                                      (new_deck_name, self.old_deck_name, self.logged_in_user.get_user_id()))

            # update UI components and internal list with new deck name
            index = self.deck_obj.get_deck_list().curselection()  # get selected deck index

            # logic to update the deck list in the UI and the internal list of deck names
            sliced_list = self.deck_obj.get_deck_names_list()[index:]  # temporary list for updating

            self.deck_obj.get_deck_names_list().remove(self.old_deck_name)  # remove old name
            self.deck_obj.get_deck_names_list().insert(index, new_deck_name)  # insert new name at correct position

            updated_sliced_list = self.deck_obj.get_deck_names_list()[index:]  # updated list for re-insertion

            # remove old entries from UI list and internal list, then re-insert updated list
            for i in range(len(sliced_list)):
                self.deck_obj.get_deck_list().delete(index)
                self.deck_obj.get_deck_names_list().pop(index)

            for deck in updated_sliced_list:
                self.deck_obj.get_deck_list().insert("END", deck)
                self.deck_obj.get_deck_names_list().append(deck)

            # close the edit window upon successful update
            self.edit_deck_window.destroy()

    def cancel(self):
        # called when the cancel button is pressed
        self.edit_deck_window.destroy()  # close the edit window without making changes


# class for editing a set within a deck, inherits database connection capabilities from DBConnector
class EditSetWindow(DBConnector):
    def __init__(self, set_obj, deck_name, logged_in_user):
        super().__init__()

        # setup the main window for the edit set interface
        self.edit_set_window = ctk.CTk()
        self.edit_set_window.title("Edit Set")  # window title

        # initialise variables to store set information, user context, and related deck
        self.set_name_entry = None  # will hold the text entry widget for new set name
        self.set_obj = set_obj  # reference to the set object being edited
        self.old_set_name = str(self.set_obj.get_set_list().get())  # current name of the set
        self.logged_in_user = logged_in_user  # user who is logged in and editing the set
        self.deck_name = deck_name  # name of the deck containing the set

        # setup UI components
        self.set_dimensions()  # set window size and position
        self.create_label()  # create label for new set name entry
        self.create_entry(self.old_set_name)  # create text entry field pre-filled with old set name
        self.create_buttons()  # create confirm and cancel buttons

        self.edit_set_window.mainloop()  # start the GUI event loop

    def set_dimensions(self):
        # calculate window size and position for centering on screen
        window_width = 400
        window_height = 110
        x = (self.edit_set_window.winfo_screenwidth() // 2) - (window_width // 2) + 20
        y = (self.edit_set_window.winfo_screenheight() // 2) - (window_height // 2) - 25
        self.edit_set_window.geometry(f"{window_width}x{window_height}+{x}+{y}")  # apply size and position
        self.edit_set_window.resizable(False, False)  # disable resizing

    def create_label(self):
        # create and place a label in the window for guiding the user
        new_set_name_label = ctk.CTkLabel(master=self.edit_set_window, text="New Set Name:")
        new_set_name_label.place(x=20, y=5)

    def create_entry(self, old_set_name):
        # create and place a text entry field for new set name, pre-filled with old set name
        self.set_name_entry = ctk.CTkEntry(master=self.edit_set_window, width=350)
        self.set_name_entry.place(x=20, y=35)
        self.set_name_entry.insert(0, old_set_name)  # pre-fill with old set name

    def create_buttons(self):
        # create and place confirm and cancel buttons with their respective event handlers
        confirm_button = ctk.CTkButton(master=self.edit_set_window, text="Confirm", width=50, command=self.confirm)
        confirm_button.place(x=250, y=75)

        cancel_button = ctk.CTkButton(master=self.edit_set_window, text="Cancel", width=50, command=self.cancel)
        cancel_button.place(x=316, y=75)

    def confirm(self):
        # called when the confirm button is pressed to update set name
        new_set_name = str(self.set_name_entry.get())  # get new set name from entry

        # check if new set name already exists to prevent duplicates
        if new_set_name in self.set_obj.get_set_names_list():
            messagebox.showerror("Error", f"You already have a set named '{new_set_name}'")  # show error message
        else:
            # retrieve deck ID for the current set
            deck_name = self.deck_name
            self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s AND user_id = %s",
                                      (deck_name, self.logged_in_user.get_user_id()))
            deck_id = self.get_cursor().fetchone()

            # update set name in the database
            self.get_cursor().execute("UPDATE sets SET name = %s WHERE name = %s AND deck_id = %s",
                                      (new_set_name, self.old_set_name, deck_id[0]))

            # logic to update the set list in the UI and the internal list of set names
            index = self.set_obj.get_set_list().curselection()  # get selected set index
            sliced_list = self.set_obj.get_set_names_list()[index:]  # temporary list for updating

            self.set_obj.get_set_names_list().remove(self.old_set_name)  # remove old name
            self.set_obj.get_set_names_list().insert(index, new_set_name)  # insert new name at correct position

            updated_sliced_list = self.set_obj.get_set_names_list()[index:]  # updated list for re-insertion

            # remove old entries from UI list and internal list, then re-insert updated list
            for i in range(len(sliced_list)):
                self.set_obj.get_set_list().delete(index)  # remove from UI list
                self.set_obj.get_set_names_list().pop(index)  # remove from internal list

            for set in updated_sliced_list:
                self.set_obj.get_set_list().insert("END", set)  # re-add to UI list
                self.set_obj.get_set_names_list().append(set)  # re-add to internal list

            self.edit_set_window.destroy()  # close the edit window upon successful update

    def cancel(self):
        # called when the cancel button is pressed
        self.edit_set_window.destroy()  # close the edit window without making changes


# class for creating a new flashcard within a set, inherits database connection capabilities from DBConnector
class CreateFlashcardWindow(DBConnector):
    def __init__(self, logged_in_user):
        super().__init__()

        # setup the main window for creating a new flashcard
        self.create_flashcard_window = ctk.CTk()
        self.create_flashcard_window.title("Add Flashcard")  # window title
        self.logged_in_user = logged_in_user  # store the currently logged in user's information

        # setup UI components
        self.set_dimensions()  # set window size and position
        self.create_labels()  # create labels for question and answer sections
        self.create_text_boxes()  # create text boxes for inputting question and answer
        self.create_button()  # create add and close buttons
        self.create_combobox()  # create combo boxes for selecting deck and set

        self.create_flashcard_window.mainloop()  # start the GUI event loop

    def set_dimensions(self):
        # calculate window size and position for centering on screen
        window_width = 700
        window_height = 700
        x = (self.create_flashcard_window.winfo_screenwidth() // 2) - (window_width // 2) - 20
        y = (self.create_flashcard_window.winfo_screenheight() // 2) - (window_height // 2) - 25
        self.create_flashcard_window.geometry(f"{window_width}x{window_height}+{x}+{y}")  # apply size and position
        self.create_flashcard_window.resizable(False, False)  # disable resizing

    def create_labels(self):
        # create and place labels for guiding the user
        question_label = ctk.CTkLabel(master=self.create_flashcard_window, text="Question", font=("Arial", 20))
        question_label.place(x=30, y=80)
        answer_label = ctk.CTkLabel(master=self.create_flashcard_window, text="Answer", font=("Arial", 20))
        answer_label.place(x=30, y=340)

    def create_text_boxes(self):
        # create and place text boxes for question and answer input
        self.question_box = ctk.CTkTextbox(master=self.create_flashcard_window, width=640, height=200, border_width=1,
                                           font=("Arial", 16))
        self.question_box.place(x=30, y=120)
        self.answer_box = ctk.CTkTextbox(master=self.create_flashcard_window, width=640, height=200, border_width=1,
                                         font=("Arial", 16))
        self.answer_box.place(x=30, y=380)

    def create_button(self):
        # create and place add and close buttons with their respective event handlers
        add_button = ctk.CTkButton(master=self.create_flashcard_window, text="Add", command=self.create_flashcard)
        add_button.place(x=380, y=650)
        close_button = ctk.CTkButton(master=self.create_flashcard_window, text="Close", command=self.close)
        close_button.place(x=530, y=650)

    def create_combobox(self):
        # prepare and display combo boxes for deck and set selection
        decks_list = []  # list to hold deck names

        self.deck_var = ctk.StringVar()

        # fetch deck names from the database and populate decks_list
        self.get_cursor().execute("SELECT name FROM decks WHERE user_id = %s", (self.logged_in_user.get_user_id(),))
        decks = self.get_cursor().fetchall()
        for deck in decks:
            decks_list.append(deck[0])

        # deck combobox for selecting a deck
        self.deck_combobox = ctk.CTkComboBox(master=self.create_flashcard_window, values=decks_list, width=310,
                                             variable=self.deck_var, command=self.show_sets)
        self.deck_combobox.set("Select Deck")
        self.deck_combobox.place(x=30, y=30)

        # set combobox, initially disabled until a deck is selected
        self.set_combobox = ctk.CTkComboBox(master=self.create_flashcard_window, width=310, state="disabled",
                                            command=self.set_selected_set)
        self.set_combobox.set("Select Set")
        self.set_combobox.place(x=360, y=30)

    def show_sets(self, selected_deck):
        # populate the set combobox based on the selected deck
        sets_list = []  # list to hold set names
        self.selected_deck = selected_deck

        # fetch set names from the database based on the selected deck
        self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s", (selected_deck,))
        deck_id = self.get_cursor().fetchone()
        self.get_cursor().execute("SELECT name FROM sets WHERE deck_id = %s", (deck_id[0],))
        sets = self.get_cursor().fetchall()
        for set in sets:
            sets_list.append(set[0])

        # update set combobox values and enable it
        self.set_combobox.configure(values=sets_list, state="normal")
        self.set_combobox.set("Select Set" if len(sets_list) > 0 else "Deck contains no sets")

    def set_selected_set(self, selected_set):
        # store the selected set
        self.selected_set = selected_set

    def create_flashcard(self):
        # handler for the add button; creates a new flashcard with the input data
        flashcard_question = self.question_box.get("0.0", "end").strip()  # get question from text box
        flashcard_answer = self.answer_box.get("0.0", "end").strip()  # get answer from text box
        date_and_time_created = datetime.now()  # get current date and time
        formatted_date_and_time_created = date_and_time_created.strftime("%Y-%m-%d %H:%M:%S")  # format date and time

        # check if question and answer are not empty
        if flashcard_question == "" or flashcard_answer == "":
            messagebox.showerror("Error", "Question or answer cannot be empty")
            self.create_flashcard_window.deiconify()
            return  # do not proceed further

        try:
            # insert the new flashcard into the database
            self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s AND user_id = %s",
                                      (self.selected_deck, self.logged_in_user.get_user_id()))
            deck_id = self.get_cursor().fetchone()

            self.get_cursor().execute("SELECT set_id FROM sets WHERE name = %s AND deck_id = %s",
                                      (self.selected_set, deck_id[0]))
            set_id = self.get_cursor().fetchone()

            self.get_cursor().execute(
                "INSERT INTO flashcards (question, answer, created, last_modified, set_id) VALUES (%s, %s, %s, %s, %s)",
                (flashcard_question, flashcard_answer, formatted_date_and_time_created,
                 formatted_date_and_time_created, set_id[0]))

            self.get_cursor().execute("SELECT LAST_INSERT_ID()")
            flashcard_id = self.get_cursor().fetchone()
            self.get_cursor().execute("INSERT INTO reviews (user_id, card_id) VALUES (%s, %s)",
                                      (self.logged_in_user.get_user_id(), flashcard_id[0]))

            messagebox.showinfo("Success", "Flashcard Created")  # show success message
            self.question_box.delete("0.0", "end")  # clear question box
            self.answer_box.delete("0.0", "end")  # clear answer box
        except:
            messagebox.showerror("Error", "Make sure you have selected both a deck and set")  # show error message
            self.create_flashcard_window.deiconify()

    def close(self):
        # handler for the close button; closes the flashcard creation window
        self.create_flashcard_window.destroy()

#
class ImportFileWindow(DBConnector):
    def __init__(self, logged_in_user):
        super().__init__()
        self.import_file_window = ctk.CTk()
        self.import_file_window.title("Import File")
        self.logged_in_user = logged_in_user

        self.set_dimensions()
        self.create_labels()
        self.create_button()
        self.create_entries()
        self.create_combobox()

        self.import_file_window.mainloop()

    def set_dimensions(self):
        window_width = 700
        window_height = 500
        x = (self.import_file_window.winfo_screenwidth() // 2) - (window_width // 2) - 20
        y = (self.import_file_window.winfo_screenheight() // 2) - (window_height // 2) - 25
        self.import_file_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.import_file_window.resizable(False, False)

    def create_labels(self):
        format_label = ctk.CTkLabel(master=self.import_file_window, text="You can import a file by clicking the button below \n The file must be a text file where the flashcards are in the format: \n {question}{seperator}{answer}", font=("Inter", 20))
        format_label.place(x=40, y=130)

        delimiter_label = ctk.CTkLabel(master=self.import_file_window,
                                    text="What seperator has been used in the file", font=("Inter", 20))
        delimiter_label.place(x=90, y=350)

    def create_button(self):
        import_file_button = ctk.CTkButton(master=self.import_file_window, text="Import File", command=self.create_flashcard_from_file)
        import_file_button.place(x=283, y=440)

    def create_entries(self):
        self.delimiter_entry = ctk.CTkEntry(master=self.import_file_window, width=30)
        self.delimiter_entry.place(x=500, y=350)

    def create_combobox(self):
        decks_list = []

        self.deck_var = ctk.StringVar()
        self.set_var = ctk.StringVar()

        set_combobox = ctk.CTkComboBox(master=self.import_file_window, width=310, state="disabled")
        set_combobox.set("Select Set")
        set_combobox.place(x=360, y=30)

        self.get_cursor().execute("SELECT name FROM decks WHERE user_id = %s", (self.logged_in_user.get_user_id(),))
        decks = self.get_cursor().fetchall()

        for deck in decks:
            decks_list.append(deck[0])

        self.deck_combobox = ctk.CTkComboBox(master=self.import_file_window, values=decks_list, width=310,
                                             variable=self.deck_var, command=self.show_sets)
        self.deck_combobox.set("Select Deck")
        self.deck_combobox.place(x=30, y=30)

        self.set_combobox = ctk.CTkComboBox(master=self.import_file_window, width=310, state="disabled",
                                            command=self.set_selected_set)
        self.set_combobox.set("Select Set")
        self.set_combobox.place(x=360, y=30)

    def show_sets(self, selected_deck):
        sets_list = []
        self.selected_deck = selected_deck

        self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s", (selected_deck,))
        deck_id = self.get_cursor().fetchone()

        self.get_cursor().execute("SELECT name FROM sets WHERE deck_id = %s", (deck_id[0],))
        sets = self.get_cursor().fetchall()

        for set in sets:
            sets_list.append(set[0])

        self.set_combobox.configure(values=sets_list, state="normal")

        if len(sets_list) > 0:
            self.set_combobox.set("Select Set")
        else:
            self.set_combobox.set("Deck contains no sets")

    def set_selected_set(self, selected_set):
        self.selected_set = selected_set

    def create_flashcard_from_file(self):
        flashcards = self.open_file()

        if flashcards == None:
            pass
        elif len(flashcards) <= 0:
            messagebox.showerror("Error", "You tried to import an empty text file")
        else:
            for card in flashcards:
                question = card[0]
                answer = card[1]

                date_and_time_created = datetime.now()
                formatted_date_and_time_created = date_and_time_created.strftime("%Y-%m-%d %H:%M:%S")

                try:
                    self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s AND user_id = %s", (self.selected_deck, self.logged_in_user.get_user_id()))
                    deck_id = self.get_cursor().fetchone()

                    self.get_cursor().execute("SELECT set_id FROM sets WHERE name = %s AND deck_id = %s", (self.selected_set, deck_id[0]))
                    set_id = self.get_cursor().fetchone()

                    self.get_cursor().execute(
                        "INSERT INTO flashcards (question, answer, created, last_modified, set_id) VALUES (%s, %s, %s, %s, %s)", (question, answer, formatted_date_and_time_created,
                     formatted_date_and_time_created, set_id[0]))

                    self.get_cursor().execute("SELECT LAST_INSERT_ID()")
                    flashcard_id = self.get_cursor().fetchone()
                    self.get_cursor().execute("INSERT INTO reviews (user_id, card_id) VALUES (%s, %s)", (self.logged_in_user.get_user_id(), flashcard_id[0]))

                except:
                    messagebox.showerror("Error", "Make sure you have selected both a deck and set")
                    break

            messagebox.showinfo("Success", "Flashcards Successfully imported")

    def open_file(self):
        file_path = filedialog.askopenfilename(initialdir="C:\\Users\\cokwu\\PycharmProjects\\NEA", title="Select A File", filetypes=(("txt files", "*.txt"), ("all files", "*")))
        delimiter = self.delimiter_entry.get()
        not_allowed_seperators = "abcdefghijklmnopqrstuvwxyz1234567890"

        try:
            # file handling. File is opened
            file = open(file_path, "r")

            flashcards = []

            if delimiter == "":
                file.seek(0)
                spaces_count = 0

                for line in file.readlines():
                    for character in line:
                        if character == " ":
                            spaces_count += 1

                    if spaces_count == 1:
                        line = line.strip()
                        flashcard = line.split(" ")
                        flashcards.append(flashcard)

                    elif spaces_count > 1:
                        if "?" in line:
                            line = line.strip()
                            flashcard = line.split("?", 1)
                            flashcard[0] += "?"
                            flashcards.append(flashcard)
                    else:
                        messagebox.showinfo("Error", "Try using a seperator instead")
                        break

                    spaces_count = 0

            elif delimiter != "":
                for line in file.readlines():
                    if delimiter in line:
                        line = line.strip()
                        flashcard = line.split(delimiter, 1)
                        flashcards.append(flashcard)
                    else:
                        messagebox.showerror("Error", "1 or more lines do not contain the specified seperator")
                        flashcards = None
                        break

            elif delimiter in not_allowed_seperators:
                messagebox.showerror("Error", "That seperator is not allowed")
                flashcards = None

            file.close()

            return flashcards

        except:
            messagebox.showerror("Error", "Error when trying to open file")


class ViewFlashcardWindow(DBConnector):
    def __init__(self, card_id, old_question, old_answer, treeview, set_id):
        super().__init__()
        self.view_flashcard_window = ctk.CTk()
        self.view_flashcard_window.title("Add Flashcard")

        self.card_id = card_id
        self.old_question = old_question
        self.old_answer = old_answer
        self.treeview = treeview
        self.set_id = set_id

        self.set_dimensions()
        self.create_labels()
        self.create_text_boxes()
        self.create_button()

        self.view_flashcard_window.mainloop()

    def set_dimensions(self):
        window_width = 700
        window_height = 700
        x = (self.view_flashcard_window.winfo_screenwidth() // 2) - (window_width // 2) - 20
        y = (self.view_flashcard_window.winfo_screenheight() // 2) - (window_height // 2) - 25
        self.view_flashcard_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.view_flashcard_window.resizable(False, False)

    def create_labels(self):
        question_label = ctk.CTkLabel(master=self.view_flashcard_window, text="Question", font=("Arial", 20))
        question_label.place(x=30, y=80)
        answer_label = ctk.CTkLabel(master=self.view_flashcard_window, text="Answer", font=("Arial", 20))
        answer_label.place(x=30, y=340)

    def create_text_boxes(self):
        self.question_box = ctk.CTkTextbox(master=self.view_flashcard_window, width=640, height=200, border_width=1,
                                           font=("Arial", 16))
        self.question_box.place(x=30, y=120)
        self.question_box.insert("0.0", self.old_question)
        self.answer_box = ctk.CTkTextbox(master=self.view_flashcard_window, width=640, height=200, border_width=1,
                                         font=("Arial", 16))
        self.answer_box.insert("0.0", self.old_answer)
        self.answer_box.place(x=30, y=380)

    def create_button(self):
        confirm_edit_button = ctk.CTkButton(master=self.view_flashcard_window, text="Confirm Edit",
                                            command=self.confirm_edit)
        confirm_edit_button.place(x=380, y=650)
        close_button = ctk.CTkButton(master=self.view_flashcard_window, text="Close", command=self.close)
        close_button.place(x=530, y=650)

    def confirm_edit(self):
        new_question = self.question_box.get("0.0", "end").strip()
        new_answer = self.answer_box.get("0.0", "end").strip()

        self.get_cursor().execute("SELECT name FROM sets WHERE set_id = %s", (self.set_id,))
        set_name = self.get_cursor().fetchone()


        selected = self.treeview.focus()
        self.treeview.item(selected, text="", values=(self.card_id, new_question, new_answer, set_name[0]))
        self.get_cursor().execute("UPDATE flashcards SET question = %s, answer = %s WHERE card_id = %s",
                                  (new_question, new_answer, self.card_id))
        messagebox.showinfo("Success", "Flashcard has been successfully edited")
        self.view_flashcard_window.destroy()

    def close(self):
        self.view_flashcard_window.destroy()


class TestWindow(DBConnector):
    def __init__(self, logged_in_user):
        super().__init__()

        self.test_window = ctk.CTk()
        self.set_dimensions()

        self.question_frame = ctk.CTkFrame(self.test_window, width=800, height=600)
        self.question_button_frame = ctk.CTkFrame(self.test_window, width=800, height=50)
        self.number_of_questions_left_frame = ctk.CTkFrame(self.test_window, width=800, height=50)

        self.customize_test = ctk.CTkFrame(self.test_window, width=700, height=500)
        self.results = ctk.CTkFrame(self.test_window, width=1000, height=700)
        self.incorrect_frame = ctk.CTkFrame(self.test_window, width=1000, height=700)
        self.scrollable_frame = ctk.CTkScrollableFrame(self.incorrect_frame, width=600, height=600)
        self.scrollable_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.logged_in_user = logged_in_user

        # list to store the questions in test
        self.questions = []
        # dictionary used to store the user's answers
        self.user_answers = {}
        self.pointer = 0
        self.timer_running = False

        self.set_dimensions()
        self.customize_test.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.create_labels()
        self.create_combobox()
        self.create_buttons()
        self.create_entries()

        self.selected_deck = None
        self.selected_set = None

        self.test_window.mainloop()

    def set_dimensions(self):
        window_width = 800
        window_height = 700
        x = (self.test_window.winfo_screenwidth() // 2) - (window_width // 2) + 55
        y = (self.test_window.winfo_screenheight() // 2) - (window_height // 2) - 35
        self.test_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.test_window.resizable(False, False)

    def create_buttons(self):
        start_test_button = ctk.CTkButton(self.customize_test, text="Start Test", command=self.start_test)
        start_test_button.place(x=285, y=350)

        previous_question_button = ctk.CTkButton(self.question_button_frame, text="Previous Question",
                                               command=self.move_to_previous_question)
        previous_question_button.place(x=250, y=11)

        next_question_button = ctk.CTkButton(self.question_button_frame, text="Next Question",
                                           command=self.move_to_next_question)
        next_question_button.place(x=400, y=11)

        view_incorrect = ctk.CTkButton(self.results, text="View Incorrect Answers",
                                            command=self.show_incorrect_answers)
        view_incorrect.place(x=340, y=600)

        back_button = ctk.CTkButton(self.incorrect_frame, text="Back", command=self.back)
        back_button.place(x=320, y=665)

    def create_textbox(self):
        self.current_question = self.questions[self.pointer]
        self.question = self.current_question.get_question()

        self.question_box = ctk.CTkTextbox(master=self.question_frame, width=750, height=100, font=("Arial", 26),
                                           wrap="word", fg_color="transparent")
        self.question_box.place(x=20, y=40)
        self.question_box.insert("0.0", self.question)
        self.question_box.configure(state="disabled")

        self.answer_box = ctk.CTkTextbox(master=self.question_frame, width=750, height=370, border_width=1,
                                         font=("Arial", 24))
        self.answer_box.place(x=20, y=180)

    def add_questions(self, include_all_sets, number_of_questions):

        self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s AND user_id = %s",
                                  (self.selected_deck, self.logged_in_user.get_user_id()))
        deck_id = self.get_cursor().fetchone()

        self.get_cursor().execute("SELECT set_id FROM sets WHERE name = %s AND deck_id = %s",
                                  (self.selected_set, deck_id[0]))
        set_id = self.get_cursor().fetchone()

        if include_all_sets == False:
            self.get_cursor().execute(
                "SELECT flashcards.card_id, question, answer FROM flashcards INNER JOIN sets ON flashcards.set_id = sets.set_id INNER JOIN decks ON decks.deck_id = sets.deck_id INNER JOIN users ON decks.user_id = users.user_id INNER JOIN reviews ON flashcards.card_id = reviews.card_id WHERE users.user_id = %s AND sets.set_id = %s ORDER BY RAND() LIMIT %s",
                (self.logged_in_user.get_user_id(), set_id[0], number_of_questions))
        else:
            self.get_cursor().execute(
                "SELECT flashcards.card_id, question, answer FROM flashcards INNER JOIN sets ON flashcards.set_id = sets.set_id INNER JOIN decks ON decks.deck_id = sets.deck_id INNER JOIN users ON decks.user_id = users.user_id INNER JOIN reviews ON flashcards.card_id = reviews.card_id WHERE users.user_id = %s ORDER BY RAND() LIMIT %s",
                (self.logged_in_user.get_user_id(), number_of_questions))

        questions = self.get_cursor().fetchall()

        for question in questions:
            question_obj = Flashcard(question[0], question[1], question[2])
            self.questions.append(question_obj)

    def create_labels(self):
        results_title_label = ctk.CTkLabel(self.results,
                                                text="Results for this test",
                                                font=("Arial", 36))
        results_title_label.place(x=250, y=50)

        self.percentage_label = ctk.CTkTextbox(self.results, font=("Inter", 100), fg_color="transparent", wrap="word", width=400, height=400)
        self.percentage_label.place(x=290, y=200)

        comment_label = ctk.CTkLabel(self.customize_test, font=("Arial", 30), text="Customize your test")
        comment_label.place(x=210, y=120)

        self.number_of_questions_label = ctk.CTkLabel(self.customize_test, font=("Inter", 20),
                                                text="How many questions should be on the test?")
        self.number_of_questions_label.place(x=100, y=230)

        test_length_label = ctk.CTkLabel(self.customize_test, font=("Inter", 20),
                                        text="How many minutes should the test take?")
        test_length_label.place(x=100, y=280)

        self.question_position_label = ctk.CTkLabel(self.number_of_questions_left_frame, font=("Arial", 16))
        self.question_position_label.place(x=30, y=13)

        self.timer_label = ctk.CTkLabel(self.number_of_questions_left_frame, font=("Arial", 16))
        self.timer_label.place(x=650, y=13)

    def create_entries(self):
        self.number_of_questions_entry = ctk.CTkEntry(master=self.customize_test, width=100)
        self.number_of_questions_entry.place(x=530, y=230)

        self.test_length_entry = ctk.CTkEntry(master=self.customize_test, width=100)
        self.test_length_entry.place(x=500, y=280)

    def create_combobox(self):
        decks_list = []

        self.deck_var = ctk.StringVar()
        self.set_var = ctk.StringVar()

        set_combobox = ctk.CTkComboBox(master=self.customize_test, width=310, state="disabled")
        set_combobox.set("Select Set")
        set_combobox.place(x=360, y=30)

        self.get_cursor().execute("SELECT name FROM decks WHERE user_id = %s", (self.logged_in_user.get_user_id(),))
        decks = self.get_cursor().fetchall()

        for deck in decks:
            decks_list.append(deck[0])

        self.deck_combobox = ctk.CTkComboBox(master=self.customize_test, values=decks_list, width=310,
                                             variable=self.deck_var, command=self.show_sets)
        self.deck_combobox.set("Select Deck")
        self.deck_combobox.place(x=30, y=30)

        self.set_combobox = ctk.CTkComboBox(master=self.customize_test, width=310, state="disabled",
                                            command=self.set_selected_set)
        self.set_combobox.set("Select Set")
        self.set_combobox.place(x=360, y=30)

    def show_sets(self, selected_deck):
        sets_list = []
        self.selected_deck = selected_deck

        self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s", (selected_deck,))
        deck_id = self.get_cursor().fetchone()

        self.get_cursor().execute("SELECT name FROM sets WHERE deck_id = %s", (deck_id[0],))
        sets = self.get_cursor().fetchall()

        for set in sets:
            sets_list.append(set[0])

        self.set_combobox.configure(values=sets_list, state="normal")

        if len(sets_list) > 0:
            self.set_combobox.set("Select Set")
        else:
            self.set_combobox.set("Deck contains no sets")

    def set_selected_set(self, selected_set):
        self.selected_set = selected_set

    def start_test(self):
        self.number_of_questions = self.number_of_questions_entry.get()
        self.test_length = self.test_length_entry.get()


        if self.number_of_questions == "" or self.test_length == "":
            messagebox.showerror("Error", "Number of questions and Test length must be filled")
            self.test_window.deiconify()
        else:
            if self.selected_deck is not None and self.selected_set is None:
                try:
                    self.number_of_questions = int(self.number_of_questions_entry.get())
                    self.test_length = int(self.test_length_entry.get())

                    if self.number_of_questions <= 0 or self.test_length <= 0:
                        messagebox.showerror("Error",
                                             "Number of questions and test length must both be integers greater that 0")
                        self.test_window.deiconify()
                    else:
                        if self.test_length >= 1440:
                            messagebox.showerror("Error", "Time left should not exceed or be day")
                            self.test_window.deiconify()
                        else:
                            self.add_questions(True, self.number_of_questions)
                            self.customize_test.destroy()
                            self.question_position_label.configure(text=f"Question {self.pointer + 1}/{len(self.questions)}")
                            self.create_textbox()
                            self.number_of_questions_left_frame.pack()
                            self.question_frame.pack()
                            self.question_button_frame.pack()
                            self.timer_running = True
                            self.countdown(self.test_length * 60)
                except:
                    messagebox.showerror("Error",
                                         "Number of questions and test length must both be integers greater that 0")
                    self.test_window.deiconify()

            elif self.selected_deck is not None and self.selected_set is not None:
                try:
                    self.number_of_questions = int(self.number_of_questions_entry.get())
                    self.test_length = int(self.test_length_entry.get())

                    if self.number_of_questions <= 0 or self.test_length <= 0:
                        messagebox.showerror("Error",
                                             "Number of questions and test length must both be integers greater that 0")
                        self.test_window.deiconify()
                    else:
                        if self.test_length >= 1440:
                            messagebox.showerror("Error", "Time left should not exceed or be a day")
                            self.test_window.deiconify()
                        else:
                            self.add_questions(False, self.number_of_questions)
                            self.customize_test.destroy()
                            self.create_textbox()
                            self.question_position_label.configure(text=f"Question {self.pointer + 1}/{len(self.questions)}")
                            self.number_of_questions_left_frame.pack()
                            self.question_frame.pack()
                            self.question_button_frame.pack()
                            self.timer_running = True
                            self.countdown(self.test_length * 60)
                except:
                    messagebox.showerror("Error",
                                         "Number of questions and test length must both be integers greater that 0")
                    self.test_window.deiconify()
            else:
                messagebox.showerror("Error", "Select a deck or set to test")
                self.test_window.deiconify()

    def move_to_next_question(self):
        user_answer = self.answer_box.get("0.0", "end").strip()

        if self.pointer < len(self.questions) - 1:
            if self.pointer not in self.user_answers:
                self.user_answers[self.pointer] = user_answer

                self.question_box.configure(state="normal")
                self.answer_box.configure(state="normal")
                self.question_box.delete("0.0", "end")
                self.answer_box.delete("0.0", "end")

                self.pointer += 1
                self.question_position_label.configure(text=f"Question {self.pointer + 1}/{len(self.questions)}")
                self.current_flashcard = self.questions[self.pointer]
                self.current_question = self.current_flashcard.get_question()

                self.question_box.insert("0.0", self.current_question)
                self.question_box.configure(state="disabled")

                self.question_frame.pack()
                self.question_button_frame.pack()
            else:
                self.user_answers[self.pointer] = user_answer

                self.question_box.configure(state="normal")
                self.answer_box.configure(state="normal")
                self.question_box.delete("0.0", "end")
                self.answer_box.delete("0.0", "end")

                self.pointer += 1
                self.question_position_label.configure(text=f"Question {self.pointer + 1}/{len(self.questions)}")

                self.current_flashcard = self.questions[self.pointer]
                self.current_question = self.current_flashcard.get_question()

                self.question_box.insert("0.0", self.current_question)

                if self.pointer not in self.user_answers:
                    pass
                else:
                    self.answer_box.insert("0.0", self.user_answers.get(self.pointer))
                    self.question_box.configure(state="disabled")

                self.question_frame.pack()
                self.question_button_frame.pack()
        else:
            if self.pointer not in self.user_answers:
                self.user_answers[self.pointer] = user_answer

            response = messagebox.askyesno("End of test?", "There are no more questions. End test?")
            self.test_window.deiconify()

            if response == 1:
                self.calculate_percentage()
                self.stop_timer()

    def move_to_previous_question(self):
        user_answer = self.answer_box.get("0.0", "end").strip()
        self.user_answers[self.pointer] = user_answer

        if self.pointer > 0:
            self.question_box.configure(state="normal")
            self.answer_box.configure(state="normal")
            self.question_box.delete("0.0", "end")
            self.answer_box.delete("0.0", "end")

            self.pointer -= 1
            self.question_position_label.configure(text=f"Question {self.pointer + 1}/{len(self.questions)}")
            self.current_flashcard = self.questions[self.pointer]
            self.current_question = self.current_flashcard.get_question()

            self.question_box.insert("0.0", self.current_question)
            self.answer_box.insert("0.0", self.user_answers.get(self.pointer))
            self.question_box.configure(state="disabled")

            self.question_frame.pack()
            self.question_button_frame.pack()

        else:
            pass

    def calculate_percentage(self):
        self.user_answers[self.pointer] = self.answer_box.get("0.0", "end").strip()

        number_of_questions = len(self.questions)
        number_correct = 0

        if len(self.user_answers) < len(self.questions):
            for i in range(len(self.user_answers), len(self.questions)):
                self.user_answers[i] = ""

        for key in self.user_answers:
            if self.user_answers[key] == self.questions[key].get_answer():
                number_correct += 1

        self.percentage_correct = (number_correct / number_of_questions) * 100
        self.percentage_label.insert("0.0", f"{number_correct}/{number_of_questions}\n{self.percentage_correct}%")
        self.number_of_questions_left_frame.forget()
        self.question_frame.forget()
        self.question_button_frame.forget()
        self.results.pack()

    def countdown(self, time_left):
        if time_left > -1 and self.timer_running is True:
            string_time_left = str(timedelta(seconds=time_left))
            self.timer_label.configure(text=f"Time left: {string_time_left}")
            self.test_window.after(1000, self.countdown, time_left - 1)
            if time_left == 0:
                messagebox.showinfo("Time Up", "Time Up! Test has ended")
                self.test_window.deiconify()
                self.stop_timer()
                self.calculate_percentage()

    def stop_timer(self):
        self.timer_running = False

    def show_incorrect_answers(self):
        for key in self.user_answers:
            if self.user_answers[key] != self.questions[key].get_answer():
                user_answer = ctk.CTkTextbox(self.scrollable_frame, width=400, height=200, font=("Arial", 20),
                                                  wrap="word")
                user_answer.insert("0.0", self.user_answers[key])
                user_answer.configure(state="disabled")
                answer_label = ctk.CTkLabel(self.scrollable_frame, text=f"Your Answer For:")
                question_label = ctk.CTkTextbox(self.scrollable_frame, width=400, height=50, font=("Arial", 14),
                                                     wrap="word", fg_color="transparent")
                question_label.insert("0.0", self.questions[key].get_question())
                answer_label.pack(side="top", pady=10)
                question_label.pack(side="top", pady=10)
                user_answer.pack(side="top", pady=10)

                correct_answer_box = ctk.CTkTextbox(self.scrollable_frame, width=400, height=200, font=("Arial", 20),
                                                     wrap="word")
                correct_answer_box.insert("0.0", self.questions[key].get_answer())
                correct_answer_box.configure(state="disabled")
                correct_answer_label = ctk.CTkLabel(self.scrollable_frame, text=f"The Correct Answer For:")
                question_label = ctk.CTkTextbox(self.scrollable_frame, width=400, height=50, font=("Arial", 14),
                                                     wrap="word", fg_color="transparent")
                question_label.insert("0.0", self.questions[key].get_question())
                correct_answer_label.pack(side="top", pady=10)
                question_label.pack(side="top", pady=10)
                correct_answer_box.pack(side="top", pady=10)

        self.results.forget()
        self.incorrect_frame.pack()

    def back(self):
        self.incorrect_frame.forget()
        self.results.pack()


class StatsWindow(DBConnector):
    def __init__(self, logged_in_user):
        super().__init__()

        self.stats_window = ctk.CTk()
        self.logged_in_user = logged_in_user

        self.stats_frame = ctk.CTkFrame(self.stats_window, width=700, height=650)
        self.stats_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.smaller_stats_frame = ctk.CTkFrame(self.stats_frame, width=650, height=600)
        self.smaller_stats_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.get_cursor().execute("SELECT COUNT(deck_id) FROM decks WHERE user_id = %s",
                                  (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()
        self.number_of_decks_created = result[0]

        self.get_cursor().execute(
            "SELECT COUNT(sets.set_id) FROM decks INNER JOIN users ON users.user_id = decks.user_id INNER JOIN sets ON decks.deck_id = sets.deck_id WHERE decks.user_id = %s",
            (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()
        self.number_of_sets_created = result[0]

        self.get_cursor().execute(
            "SELECT COUNT(card_id) FROM decks INNER JOIN users ON users.user_id = decks.user_id INNER JOIN sets ON sets.deck_id = decks.deck_id INNER JOIN flashcards ON flashcards.set_id = sets.set_id WHERE users.user_id = %s",
            (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()
        self.number_of_flashcard_created = result[0]

        self.get_cursor().execute(
            "SELECT SUM(flashcards.study_time) FROM decks INNER JOIN users ON users.user_id = decks.user_id INNER JOIN sets ON sets.deck_id = decks.deck_id INNER JOIN flashcards ON flashcards.set_id = sets.set_id WHERE users.user_id = %s",
            (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()
        study_time_seconds = result[0]

        if study_time_seconds != None:
            if study_time_seconds < 60:
                self.study_time = f"{round(study_time_seconds)} seconds"
            elif study_time_seconds < 3600:
                minutes = study_time_seconds // 60
                seconds = study_time_seconds % 60
                self.study_time = f"{minutes} minutes and {seconds} seconds"
            else:
                hours = study_time_seconds // 3600
                minutes = study_time_seconds % 3600
                self.study_time = f"{hours} minutes and {minutes} seconds"
        else:
            self.study_time = f"{str(0)} seconds"

        self.get_cursor().execute(
            "SELECT AVG(review_duration) FROM reviews INNER JOIN users ON users.user_id = reviews.user_id WHERE users.user_id = %s AND review_duration > 0",
            (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()
        self.average_time = result[0]

        if self.average_time == None:
            self.average_time = 0

        self.get_cursor().execute(
            "SELECT COUNT(last_review_date) FROM reviews INNER JOIN users ON users.user_id = reviews.user_id WHERE users.user_id = %s AND DATE(reviews.last_review_date) = CURDATE()",
            (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()
        self.number_of_flashcards_today = result[0]

        if self.number_of_flashcards_today == None:
            self.number_of_flashcards_today = 0

        self.get_cursor().execute("SELECT current_streak, longest_streak FROM users WHERE user_id = %s",
                                  (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()

        self.current_streak = result[0]
        self.longest_streak = result[1]

        self.set_dimensions()
        self.create_labels()

        self.stats_window.mainloop()

    def set_dimensions(self):
        window_width = 700
        window_height = 650
        x = (self.stats_window.winfo_screenwidth() // 2) - (window_width // 2) + 55
        y = (self.stats_window.winfo_screenheight() // 2) - (window_height // 2) - 35
        self.stats_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.stats_window.resizable(False, False)

    def create_labels(self):
        comment_label = ctk.CTkLabel(self.smaller_stats_frame, text="Here are your stats",
                                    font=("Arial", 30))
        comment_label.place(x=180, y=30)

        current_streak_label = ctk.CTkLabel(self.smaller_stats_frame, text=f"Current streak: {self.current_streak}",
                                           font=("Inter", 18))
        current_streak_label.place(x=50, y=120)

        longest_streak_label = ctk.CTkLabel(self.smaller_stats_frame, text=f"Longest streak: {self.longest_streak}",
                                           font=("Inter", 18))
        longest_streak_label.place(x=50, y=180)

        flashcards_studied_today_label = ctk.CTkLabel(self.smaller_stats_frame,
                                                     text=f"Flashcards studied today: {self.number_of_flashcards_today}",
                                                     font=("Inter", 18))
        flashcards_studied_today_label.place(x=50, y=240)

        average_time_per_review_label = ctk.CTkLabel(self.smaller_stats_frame,
                                                    text=f"Average time taken per flashcard: {round(self.average_time)}s/card",
                                                    font=("Inter", 18))
        average_time_per_review_label.place(x=50, y=300)

        total_time_studying_label = ctk.CTkLabel(self.smaller_stats_frame,
                                                text=f"You have studied using this app for: {self.study_time}",
                                                font=("Inter", 18))
        total_time_studying_label.place(x=50, y=360)

        number_of_decks_created_label = ctk.CTkLabel(self.smaller_stats_frame,
                                                    text=f"Number of decks you have created: {self.number_of_decks_created}",
                                                    font=("Inter", 18))
        number_of_decks_created_label.place(x=50, y=420)

        number_of_sets_created_label = ctk.CTkLabel(self.smaller_stats_frame,
                                                   text=f"Number of sets you have created: {self.number_of_sets_created}",
                                                   font=("Inter", 18))
        number_of_sets_created_label.place(x=50, y=480)

        number_of_flashcards_created_label = ctk.CTkLabel(self.smaller_stats_frame,
                                                         text=f"Number of flashcards you have created: {self.number_of_flashcard_created}",
                                                         font=("Inter", 18))
        number_of_flashcards_created_label.place(x=50, y=540)


class App(DBConnector):
    def __init__(self):
        super().__init__()

        login = LoginWindow()
        self.logged_in_user = login.get_user_obj()

        self.app = ctk.CTk()
        self.app.title("Home")

        if self.logged_in_user is not None:
            self.side_menu = ctk.CTkFrame(self.app, width=200, height=700)
            self.side_menu.pack(side="left")
            self.home_decks_pg = ctk.CTkFrame(self.app, width=800, height=700)
            self.home_decks_pg.pack(side="right")

            self.home_sets_pg = ctk.CTkFrame(self.app, width=800, height=700)
            self.browse_flashcards_pg = ctk.CTkFrame(self.app, width=800, height=700)
            self.account_pg = ctk.CTkFrame(self.app, width=800, height=700)

            self.create_images()
            self.decks_frame = ctk.CTkFrame(master=self.home_decks_pg, width=500, height=500)
            self.decks_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
            self.sets_frame = ctk.CTkFrame(master=self.home_sets_pg, width=500, height=500)
            self.sets_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

            self.flashcards_frame = ctk.CTkFrame(master=self.browse_flashcards_pg, width=700, height=500)
            self.flashcards_frame.place(relx=0.5, rely=0.55, anchor=tk.CENTER)

            self.account_frame = ctk.CTkScrollableFrame(self.account_pg, width=700, height=600)
            self.account_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

            self.hello_message = ctk.CTkLabel(self.account_frame, text=f"Hi {self.logged_in_user.get_first_name()}!",
                                              font=("Arial", 26))
            self.hello_message.pack(pady=10)

            self.comment = ctk.CTkLabel(self.account_frame, text="Make changes to your account here",
                                        font=("Arial", 18))
            self.comment.pack(pady=10)

            self.change_username_frame = ctk.CTkFrame(self.account_frame, width=600, height=200)
            self.change_username_frame.pack(pady=13)

            self.change_email_frame = ctk.CTkFrame(self.account_frame, width=600, height=200)
            self.change_email_frame.pack(pady=13)

            self.change_name_frame = ctk.CTkFrame(self.account_frame, width=600, height=250)
            self.change_name_frame.pack(pady=13)

            self.change_password_frame = ctk.CTkFrame(self.account_frame, width=600, height=300)
            self.change_password_frame.pack(pady=13)

            self.change_daily_limit_frame = ctk.CTkFrame(self.account_frame, width=600, height=200)
            self.change_daily_limit_frame.pack(pady=13)

            self.set_dimensions()
            self.create_list_box()
            self.create_labels()
            self.create_entries()
            self.create_buttons()
            self.create_treeview()

            self.app.mainloop()

    def set_dimensions(self):
        window_width = 1000
        window_height = 700
        x = (self.app.winfo_screenwidth() // 2) - (window_width // 2) + 55
        y = (self.app.winfo_screenheight() // 2) - (window_height // 2) - 35
        self.app.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.app.resizable(False, False)

    def create_images(self):
        window_width = 800
        window_height = 700
        background_image = ctk.CTkImage(Image.open("bg3.jpg"), size=(window_width, window_height))
        background_image_label = ctk.CTkLabel(self.home_decks_pg, image=background_image, text="")
        background_image_label.pack()

        background_image2 = ctk.CTkImage(Image.open("bg3.jpg"), size=(window_width, window_height))
        background_image2_label = ctk.CTkLabel(self.home_sets_pg, image=background_image2, text="")
        background_image2_label.pack()

        background_image3 = ctk.CTkImage(Image.open("bg3.jpg"), size=(window_width, window_height))
        background_image3_label = ctk.CTkLabel(self.browse_flashcards_pg, image=background_image3, text="")
        background_image3_label.pack()

        background_image4 = ctk.CTkImage(Image.open("bg3.jpg"), size=(window_width, window_height))
        background_image3_label = ctk.CTkLabel(self.account_pg, image=background_image4, text="")
        background_image3_label.pack()

    def create_list_box(self):
        self.deck_list = CTkListbox(master=self.decks_frame, width=450, height=450)
        self.deck_list.place(x=15, y=15)
        self.deck_names_list = []

        user_id = self.logged_in_user.get_user_id()

        self.get_cursor().execute("SELECT name FROM decks WHERE user_id = %s", (user_id,))
        decks = self.get_cursor().fetchall()

        for deck in decks:
            self.deck_list.insert("END", str(deck[0]))
            self.deck_names_list.append(str(deck[0]))

        self.deck_obj = Decks(self.deck_list, self.deck_names_list)

    def create_buttons(self):
        # side menu buttons
        import_file_button = ctk.CTkButton(master=self.side_menu, width=150, height=20, text="Import File",
                                        font=("Inter", 20), fg_color="transparent", text_color=("black", "white"), command=self.open_import_file_window)
        import_file_button.place(x=21, y=20)

        home_button = ctk.CTkButton(master=self.side_menu, width=150, height=20, text="Home", font=("Arial", 20),
                                    fg_color="transparent", text_color=("black", "white"), command=self.home)
        home_button.place(x=21, y=200)

        browse_button = ctk.CTkButton(master=self.side_menu, width=150, height=20, text="Browse", font=("Inter", 20),
                                      fg_color="transparent", text_color=("black", "white"), command=self.browse)
        browse_button.place(x=21, y=250)

        add_button = ctk.CTkButton(master=self.side_menu, width=150, height=20, text="Add", font=("Inter", 20),
                                   fg_color="transparent", text_color=("black", "white"),
                                   command=self.open_create_flashcard_window)
        add_button.place(x=21, y=300)

        test_button = ctk.CTkButton(master=self.side_menu, width=150, height=20, text="Test", font=("Inter", 20),
                                    fg_color="transparent", text_color=("black", "white"),
                                    command=self.open_test_window)
        test_button.place(x=21, y=350)

        stats_button = ctk.CTkButton(master=self.side_menu, width=150, height=20, text="Stats", font=("Inter", 20),
                                     fg_color="transparent", text_color=("black", "white"),
                                     command=self.open_stats_window)
        stats_button.place(x=21, y=400)

        account_button = ctk.CTkButton(master=self.side_menu, width=150, height=20, text="Account", font=("Inter", 20),
                                       fg_color="transparent", text_color=("black", "white"), command=self.account)
        account_button.place(x=21, y=450)

        logout_button = ctk.CTkButton(master=self.side_menu, width=150, height=20, text="Logout",
                                        font=("Inter", 20), fg_color="transparent", text_color=("black", "white"), command=self.logout)
        logout_button.place(x=21, y=620)

        # home_pg buttons
        create_deck_button = ctk.CTkButton(master=self.home_decks_pg, text="Create Deck", fg_color=["gray86", "gray17"],
                                           command=self.open_create_deck_window)
        create_deck_button.place(x=100, y=630)

        change_deck_name_button = ctk.CTkButton(master=self.home_decks_pg, text="Change Deck Name",
                                                fg_color=["gray86", "gray17"], command=self.open_edit_deck_window)
        change_deck_name_button.place(x=250, y=630)

        select_button = ctk.CTkButton(master=self.home_decks_pg, text="Open", fg_color=["gray86", "gray17"],
                                      command=self.open)
        select_button.place(x=400, y=630)

        delete_deck_button = ctk.CTkButton(master=self.home_decks_pg, text="Delete Deck", fg_color=["gray86", "gray17"],
                                           command=self.delete_deck)
        delete_deck_button.place(x=550, y=630)

        # sets_pg
        back_button = ctk.CTkButton(master=self.home_sets_pg, text="Back", fg_color=["gray86", "gray17"],
                                    command=self.back, width=50, height=30)
        back_button.place(x=10, y=10)

        create_set_button = ctk.CTkButton(master=self.home_sets_pg, text="Create Set", fg_color=["gray86", "gray17"],
                                          command=self.open_create_set_window)
        create_set_button.place(x=100, y=630)

        change_set_name_button = ctk.CTkButton(master=self.home_sets_pg, text="Change Set Name",
                                               fg_color=["gray86", "gray17"], command=self.open_edit_set_window)
        change_set_name_button.place(x=250, y=630)

        study_button = ctk.CTkButton(master=self.home_sets_pg, text="Study set", fg_color=["gray86", "gray17"],
                                     command=self.study_set)
        study_button.place(x=400, y=630)

        delete_set_button = ctk.CTkButton(master=self.home_sets_pg, text="Delete Set", fg_color=["gray86", "gray17"],
                                          command=self.delete_set)
        delete_set_button.place(x=550, y=630)

        # browse_pg
        view_flashcard_button = ctk.CTkButton(master=self.browse_flashcards_pg, text="View Flashcard",
                                              fg_color=["gray86", "gray17"], command=self.open_view_flashcard_window)
        view_flashcard_button.place(x=160, y=650)

        delete_flashcard_button = ctk.CTkButton(master=self.browse_flashcards_pg, text="Select All",
                                                fg_color=["gray86", "gray17"])
        delete_flashcard_button.place(x=320, y=650)

        delete_all_flashcard_button = ctk.CTkButton(master=self.browse_flashcards_pg, text="Delete",
                                                    fg_color=["gray86", "gray17"], command=self.delete_flashcard)
        delete_all_flashcard_button.place(x=480, y=650)

        search_flashcard_button = ctk.CTkButton(master=self.browse_flashcards_pg, text="Search",
                                                fg_color=["gray86", "gray17"], command=self.search_flashcard)
        search_flashcard_button.place(x=580, y=80)

        # account_pg
        change_username_button = ctk.CTkButton(master=self.change_username_frame, text="Update",
                                               command=self.update_username)
        change_username_button.place(x=40, y=130)

        change_username_button = ctk.CTkButton(master=self.change_email_frame, text="Update", command=self.update_email)
        change_username_button.place(x=40, y=130)

        change_name_button = ctk.CTkButton(master=self.change_name_frame, text="Update", command=self.update_name)
        change_name_button.place(x=40, y=180)

        change_password_button = ctk.CTkButton(master=self.change_password_frame, text="Update",
                                               command=self.update_password)
        change_password_button.place(x=40, y=230)

        change_daily_card_limit_button = ctk.CTkButton(master=self.change_daily_limit_frame, text="Update",
                                               command=self.update_daily_card_limit)
        change_daily_card_limit_button.place(x=40, y=130)

    def create_entries(self):
        current_username = self.logged_in_user.get_username()

        self.search_flashcard_entry = ctk.CTkEntry(master=self.browse_flashcards_pg, width=500,
                                                   placeholder_text="Search for a flashcard")
        self.search_flashcard_entry.place(x=50, y=80)

        self.username_entry = ctk.CTkEntry(master=self.change_username_frame, width=500)
        self.username_entry.insert(0, self.logged_in_user.get_username())
        self.username_entry.place(x=40, y=80)

        self.email_entry = ctk.CTkEntry(master=self.change_email_frame, width=500)
        self.email_entry.insert(0, self.logged_in_user.get_email())
        self.email_entry.place(x=40, y=80)

        self.fname_entry = ctk.CTkEntry(master=self.change_name_frame, width=500)
        self.fname_entry.insert(0, self.logged_in_user.get_first_name())
        self.fname_entry.place(x=40, y=80)

        self.lname_entry = ctk.CTkEntry(master=self.change_name_frame, width=500)
        self.lname_entry.insert(0, self.logged_in_user.get_last_name())
        self.lname_entry.place(x=40, y=130)

        self.__old_password_entry = ctk.CTkEntry(master=self.change_password_frame, width=500,
                                               placeholder_text="Old password")
        self.__old_password_entry.place(x=40, y=80)

        self.__new_password_entry = ctk.CTkEntry(master=self.change_password_frame, width=500,
                                               placeholder_text="New password")
        self.__new_password_entry.place(x=40, y=130)

        self.__confirm_password_entry = ctk.CTkEntry(master=self.change_password_frame, width=500,
                                                   placeholder_text="Confirm New password")
        self.__confirm_password_entry.place(x=40, y=180)

        self.daily_flashcard_limit_entry = ctk.CTkEntry(master=self.change_daily_limit_frame, width=500)
        self.daily_flashcard_limit_entry.insert(0, self.logged_in_user.get_daily_flashcard_limit())
        self.daily_flashcard_limit_entry.place(x=40, y=80)

    def create_labels(self):
        change_username = ctk.CTkLabel(master=self.change_username_frame, text="Change your username",
                                       font=("Arial", 20))
        change_username.place(x=40, y=30)

        change_email = ctk.CTkLabel(master=self.change_email_frame, text="Change your email",
                                    font=("Arial", 20))
        change_email.place(x=40, y=30)

        change_name = ctk.CTkLabel(master=self.change_name_frame, text="Change your name",
                                   font=("Arial", 20))
        change_name.place(x=40, y=30)

        change_password = ctk.CTkLabel(master=self.change_password_frame, text="Change your password",
                                       font=("Arial", 20))
        change_password.place(x=40, y=30)

        change_daily_flashcard_limit_label = ctk.CTkLabel(master=self.change_daily_limit_frame, text="Change your daily card limit",
                                       font=("Arial", 20))
        change_daily_flashcard_limit_label.place(x=40, y=30)

    def create_treeview(self):
        style = ttk.Style()
        style.theme_use("classic")
        style.configure("Treeview", background="#333333", fieldbackground="#333333")
        style.map("Treeview", background=[("selected", "#1e5a79")])

        cols = ["ID", "Question", "Answer", "Set"]
        self.treeview = ttk.Treeview(self.flashcards_frame, show="headings", height=27, columns=cols)
        self.treeview.tag_configure("white")

        for col_name in cols:
            self.treeview.heading(col_name, text=col_name)

        self.get_cursor().execute(
            "SELECT card_id, question, answer, sets.name FROM flashcards INNER JOIN sets ON flashcards.set_id = sets.set_id INNER JOIN decks ON sets.deck_id = decks.deck_id WHERE decks.user_id = %s",
            (self.logged_in_user.get_user_id(),))
        flashcards = self.get_cursor().fetchall()

        for tuple in flashcards:
            self.treeview.insert("", tk.END, values=tuple)

        scrollbar = ctk.CTkScrollbar(self.flashcards_frame, command=self.treeview.yview, height=450)
        scrollbar.place(x=673, y=28)

        self.treeview.configure(yscrollcommand=scrollbar.set)

        for item_id in self.treeview.get_children():
            self.change_text_color(item_id, "white")

        self.treeview.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

    def change_text_color(self, item_id, color):
        self.treeview.tag_configure(color, foreground=color)
        self.treeview.item(item_id, tags=(color,))

    def delete_deck(self):
        try:
            index = self.deck_obj.get_deck_list().curselection()
            deck_name = str(self.deck_obj.get_deck_list().get())
            self.deck_obj.get_deck_list().delete(index)

            self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s", (deck_name,))
            deck_id = self.get_cursor().fetchone()

            self.get_cursor().execute("DELETE FROM sets WHERE deck_id = %s", (deck_id[0],))

            self.get_cursor().execute("DELETE FROM decks WHERE name = %s", (deck_name,))

            self.deck_obj.get_deck_names_list().remove(deck_name)
        except:
            if len(self.deck_obj.get_deck_names_list()) == 0:
                messagebox.showerror("Error", "You currently have no decks")
                self.app.deiconify()
            elif self.deck_obj.get_deck_list().get() is None:
                messagebox.showerror("Error", "You have not selected a deck")
                self.app.deiconify()
            elif self.deck_obj.get_deck_list().get() not in self.deck_obj.get_deck_names_list():
                messagebox.showerror("Error", "You have not selected a deck")
                self.app.deiconify()

    def delete_set(self):
        try:
            index = self.set_obj.get_set_list().curselection()
            set_name = str(self.set_obj.get_set_list().get())
            self.set_obj.get_set_list().delete(index)

            self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s",
                                      (self.deck_obj.get_deck_list().get(),))
            deck_id = self.get_cursor().fetchone()

            self.get_cursor().execute("DELETE FROM sets WHERE deck_id = %s AND name = %s", (deck_id[0], set_name))
        except:
            if len(self.set_obj.get_set_names_list()) == 0:
                messagebox.showerror("Error", "You currently have no sets")
                self.app.deiconify()
            elif self.set_obj.get_set_list().get() is None:
                messagebox.showerror("Error", "You have not selected a set")
                self.app.deiconify()
            elif self.set_obj.get_set_list().get() not in self.set_obj.get_set_names_list():
                messagebox.showerror("Error", "You have not selected a set")
                self.app.deiconify()

    def delete_flashcard(self):
        selected = self.treeview.selection()
        selected_values = []
        card_ids = []

        for item_id in selected:
            values = self.treeview.item(item_id, "values")
            selected_values.append(values)

        for value in selected_values:
            card_ids.append(value[0])

        if len(selected_values) > 0:
            for record in selected:
                self.treeview.delete(record)

            for id in card_ids:
                self.get_cursor().execute("DELETE FROM reviews WHERE card_id = %s", (id,))
                self.get_cursor().execute("DELETE FROM flashcards WHERE card_id = %s", (id,))
        else:
            messagebox.showerror("Error", "You have no flashcards")

    def open_create_deck_window(self):
        create_deck = CreateDeckWindow(self.deck_obj, self.logged_in_user)

    def open_create_set_window(self):
        deck_name = self.deck_obj.get_deck_list().get()
        self.get_cursor().execute("SELECT deck_id FROM decks WHERE name = %s", (deck_name,))
        deck_id = self.get_cursor().fetchone()

        create_set = CreateSetWindow(self.set_obj, deck_id[0])

    def open_edit_deck_window(self):
        try:
            if len(self.deck_obj.get_deck_names_list()) == 0:
                messagebox.showerror("Error", "You currently have no decks")
                self.app.deiconify()
            else:
                if self.deck_obj.get_deck_list().get() is None or self.deck_obj.get_deck_list().get() not in self.deck_obj.get_deck_names_list():
                    messagebox.showerror("Error", "You have not selected a deck")
                    self.app.deiconify()
                else:
                    edit_deck = EditDeckWindow(self.deck_obj, self.logged_in_user)
        except:
            if len(self.deck_obj.get_deck_names_list()) == 0:
                messagebox.showerror("Error", "You currently have no decks")
                self.app.deiconify()
            else:
                messagebox.showerror("Error", "You have not selected a deck")
                self.app.deiconify()

    def open_edit_set_window(self):
        try:
            if len(self.set_obj.get_set_names_list()) == 0:
                messagebox.showerror("Error", "You currently have no sets")
                self.app.deiconify()
            else:
                if self.set_obj.get_set_list().get() is None or self.set_obj.get_set_list().get() not in self.set_obj.get_set_names_list():
                    messagebox.showerror("Error", "You have not selected a set")
                    self.app.deiconify()
                else:
                    edit_set = EditSetWindow(self.set_obj, str(self.deck_obj.get_deck_list().get()),
                                             self.logged_in_user)
        except:
            if len(self.set_obj.get_set_names_list()) == 0:
                messagebox.showerror("Error", "You currently have no sets")
                self.app.deiconify()
            else:
                messagebox.showerror("Error", "You have not selected a set")
                self.app.deiconify()

    def open(self):
        if len(self.deck_obj.get_deck_names_list()) == 0:
            messagebox.showerror("Error", "You currently have no decks")
        elif self.deck_obj.get_deck_list().get() is None:
            messagebox.showerror("Error", "You have not selected a deck to open")
        elif str(self.deck_obj.get_deck_list().get()) not in self.deck_obj.get_deck_names_list():
            messagebox.showerror("Error", "You have not selected a deck to open")
        else:
            self.home_decks_pg.forget()
            self.home_sets_pg.pack(side="right")
            self.selected_deck = self.deck_list.get()

            self.set_list = CTkListbox(master=self.sets_frame, width=450, height=450)
            self.set_list.place(x=15, y=15)
            self.set_names_list = []

            self.get_cursor().execute("SELECT deck_id FROM decks WHERE user_id = %s AND name = %s",
                                      (self.logged_in_user.get_user_id(), self.selected_deck))
            deck_id = self.get_cursor().fetchone()

            self.get_cursor().execute("SELECT name FROM sets WHERE deck_id = %s", (deck_id[0],))
            sets = self.get_cursor().fetchall()

            for set in sets:
                self.set_list.insert("END", str(set[0]))
                self.set_names_list.append(str(set[0]))

            self.set_obj = Sets(self.set_list, self.set_names_list)

    def open_import_file_window(self):
        import_file_window = ImportFileWindow(self.logged_in_user)

    def open_create_flashcard_window(self):
        create_flashcard = CreateFlashcardWindow(self.logged_in_user)

    def open_view_flashcard_window(self):
        selected = self.treeview.selection()
        values = self.treeview.item(selected, "values")

        if len(values) > 0:
            card_id = values[0]
            question = values[1]
            answer = values[2]

            self.get_cursor().execute("SELECT set_id FROM flashcards WHERE card_id = %s", (card_id,))
            set_id = self.get_cursor().fetchone()

            view_flashcard = ViewFlashcardWindow(card_id, question, answer, self.treeview, set_id[0])
        else:
            pass

    def open_test_window(self):
        test_window = TestWindow(self.logged_in_user)

    def search_flashcard(self):

        if self.search_flashcard_entry.get() == "":
            for i in self.treeview.get_children():
                self.treeview.delete(i)

            self.get_cursor().execute(
                "SELECT card_id, question, answer, sets.name FROM flashcards INNER JOIN sets ON flashcards.set_id = sets.set_id INNER JOIN decks ON sets.deck_id = decks.deck_id WHERE decks.user_id = %s",
                (self.logged_in_user.get_user_id(),))

            flashcards = self.get_cursor().fetchall()

            for tuple in flashcards:
                self.treeview.insert("", tk.END, values=tuple)

            for item_id in self.treeview.get_children():
                self.change_text_color(item_id, "white")
        else:
            for i in self.treeview.get_children():
                self.treeview.delete(i)
            self.get_cursor().execute(
                "SELECT card_id, question, answer, sets.name FROM flashcards INNER JOIN sets ON flashcards.set_id = sets.set_id INNER JOIN decks ON sets.deck_id = decks.deck_id WHERE decks.user_id = %s AND question LIKE %s",
                (self.logged_in_user.get_user_id(), "%" + self.search_flashcard_entry.get() + "%"))
            flashcards = self.get_cursor().fetchall()

            for tuple in flashcards:
                self.treeview.insert("", tk.END, values=tuple)

            for item_id in self.treeview.get_children():
                self.change_text_color(item_id, "white")

    def study_set(self):
        try:
            self.get_cursor().execute("SELECT deck_id FROM decks WHERE user_id = %s AND name = %s",
                                      (self.logged_in_user.get_user_id(), self.selected_deck))
            deck_id = self.get_cursor().fetchone()

            self.get_cursor().execute("SELECT set_id FROM sets WHERE deck_id = %s AND name = %s",
                                      (deck_id[0], self.set_obj.get_set_list().get()))
            set_id = self.get_cursor().fetchone()

            study_set = ReviewWindow(self.logged_in_user, set_id[0])

        except:
            messagebox.showerror("Error", "You have not selected a set")

    def home(self):
        self.browse_flashcards_pg.forget()
        self.account_pg.forget()
        self.home_decks_pg.pack(side="right")
        self.home_sets_pg.pack(side="right")

    def browse(self):
        self.home_decks_pg.forget()
        self.home_sets_pg.forget()
        self.account_pg.forget()
        self.browse_flashcards_pg.pack(side="right")

    def account(self):
        self.home_decks_pg.forget()
        self.home_sets_pg.forget()
        self.browse_flashcards_pg.forget()
        self.account_pg.pack(side="right")

    def update_username(self):
        new_username = self.username_entry.get()

        if new_username == self.logged_in_user.get_username():
            pass
        else:
            if valid_username(new_username) is True:
                if username_exists(new_username) is False:
                    self.get_cursor().execute("UPDATE users SET username = %s WHERE user_id = %s",
                                              (new_username, self.logged_in_user.get_user_id()))
                    messagebox.showinfo("Success", "Username has been updated successfully")
                    self.logged_in_user.set_username(new_username)
                else:
                    messagebox.showerror("Error", "This username has already been taken")
            else:
                messagebox.showerror("Error",
                                     "Username must be 6 or more characters and must not contain special characters")

    def update_email(self):
        new_email = self.email_entry.get()

        if new_email == self.logged_in_user.get_username():
            pass
        else:
            if valid_email(new_email) is True:
                if email_exists(new_email) is False:
                    self.get_cursor().execute("UPDATE users SET email = %s WHERE user_id = %s",
                                              (new_email, self.logged_in_user.get_user_id()))
                    messagebox.showinfo("Success", "Email has been updated successfully")
                    self.logged_in_user.set_email(new_email)
                else:
                    messagebox.showerror("Error", "An account already has this email associated to it")
            else:
                messagebox.showerror("Error", "Invalid email")

    def update_name(self):
        new_first_name = self.fname_entry.get()
        new_last_name = self.lname_entry.get()

        if new_first_name == self.logged_in_user.get_first_name() and new_last_name == self.logged_in_user.get_last_name():
            pass
        else:
            if new_first_name != self.logged_in_user.get_first_name() and new_last_name != self.logged_in_user.get_last_name():
                self.get_cursor().execute("UPDATE users SET firstname = %s, lastname = %s WHERE user_id = %s",
                                          (new_first_name, new_last_name, self.logged_in_user.get_user_id()))
                self.logged_in_user.set_first_name(new_first_name)
                self.logged_in_user.set_last_name(new_last_name)
                messagebox.showinfo("Success", "First and Last name have been updated successfully")
            elif new_first_name != self.logged_in_user.get_first_name():
                self.get_cursor().execute("UPDATE users SET firstname = %s WHERE user_id = %s",
                                          (new_first_name, self.logged_in_user.get_user_id()))
                messagebox.showinfo("Success", "First name has been updated successfully")
                self.logged_in_user.set_first_name(new_first_name)
            elif new_last_name != self.logged_in_user.get_last_name():
                self.get_cursor().execute("UPDATE users SET lastname = %s WHERE user_id = %s",
                                          (new_last_name, self.logged_in_user.get_user_id()))
                messagebox.showinfo("Success", "Last name has been updated successfully")
                self.logged_in_user.set_last_name(new_last_name)

    def update_password(self):
        old_password = self.__old_password_entry.get()
        new_password = self.__new_password_entry.get()
        confirm_password = self.__confirm_password_entry.get()

        if bcrypt.checkpw(old_password.encode("utf-8"),
                          self.logged_in_user.get_hashed_password().encode("utf-8")) is True:
            if valid_password(new_password) is not True:
                error_message = valid_password(new_password)
                messagebox.showerror("Error", error_message)
            else:
                if new_password == confirm_password:
                    hashed_password = hash_password(new_password)
                    self.get_cursor().execute("UPDATE users SET hashed_password = %s WHERE user_id = %s",
                                              (hashed_password, self.logged_in_user.get_user_id()))
                    messagebox.showinfo("Success", "Success")
                else:
                    messagebox.showerror("Error", "Password does not match Confirm Password")
        else:
            messagebox.showerror("Error", "The old password is incorrect")

    def update_daily_card_limit(self):
        try:
            new_daily_card_limit = int(self.daily_flashcard_limit_entry.get())
            self.get_cursor().execute("UPDATE users SET daily_flashcard_limit = %s WHERE user_id = %s", (new_daily_card_limit, self.logged_in_user.get_user_id()))
            self.logged_in_user.set_daily_flashcard_limit(new_daily_card_limit)
            messagebox.showinfo("Success", "Daily flashcard limit updated")
        except:
            messagebox.showerror("Error", "Daily flashcard limit should be an integer")

    def open_stats_window(self):
        stats_window = StatsWindow(self.logged_in_user)

    def back(self):
        self.home_sets_pg.forget()
        self.home_decks_pg.pack(side="right")

    def update_streak(self):
        today = datetime.now().date()
        yesterday = today - timedelta(days=1)

        self.get_cursor().execute(
            "SELECT current_streak, longest_streak, DATE(last_streak_update) FROM users WHERE user_id = %s",
            (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()
        current_streak = result[0]
        longest_streak = result[1]
        last_streak_update_str = result[2]

        if last_streak_update_str is not None:
            last_streak_update = datetime.strptime(last_streak_update_str, "%Y-%m-%d").date()
        else:
            last_streak_update = None

        if last_streak_update == yesterday:
            current_streak += 1
        elif last_streak_update and last_streak_update < yesterday:
            current_streak = 0
        elif last_streak_update is None:
            current_streak = 1

        if current_streak > longest_streak:
            longest_streak = current_streak

        formatted_last_streak_update = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.get_cursor().execute(
            "UPDATE users SET current_streak = %s, longest_streak = %s, last_streak_update = %s WHERE user_id = %s",
            (current_streak, longest_streak, formatted_last_streak_update, self.logged_in_user.get_user_id()))

    def logout(self):
        response = messagebox.askyesno("Logout", "Are you sure you want to logout?")
        if response == 1:
            self.app.destroy()
            messagebox.showinfo("Success", "Successfully logged out")


# class used to store the details of a flashcard
class Flashcard:
    def __init__(self, flashcard_id, question, answer):
        # attributes are initialised
        self.flashcard_id = flashcard_id
        self.question = question
        self.answer = answer
        self.consecutive_correct = 0
        self.displayed = False

    # getter used to return a flashcard's id
    def get_flashcard_id(self):
        return self.flashcard_id

    # getter used to return a flashcard's question
    def get_question(self):
        return self.question

    # getter used to return a flashcard's answer
    def get_answer(self):
        return self.answer

    # getter used to return the number of times the flashcard has been answered correctly in a row
    def get_consecutive_correct(self):
        return self.consecutive_correct

    # setter used to change the number of times the flashcard has been answered correctly in a row
    def set_consecutive_correct(self, number):
        self.consecutive_correct = number

    # getter used to return whether the flashcard has been displayed before or not
    def get_status(self):
        return self.displayed

    # setter used to change the status of the flashcard
    def set_status(self, status):
        self.displayed = status

# class used to represent a queue data structure
class Queue:
    def __init__(self):
        # queue, front pointer and back pointer are initialised
        self.queue = []
        self.front_pointer = 0
        self.rear_pointer = 0

    # method used to check if the queue is empty
    def isEmpty(self):
        if self.rear_pointer == 0:
            return True

    # method used to add a new item to the back of the queue
    def enqueue(self, item):
        self.queue.insert(self.rear_pointer, item)
        self.rear_pointer += 1

    # method used to remove an item from the front of the queue and return it
    def dequeue(self):
        item = self.queue[self.front_pointer]
        self.queue.pop(self.front_pointer)
        self.rear_pointer -= 1
        return item


class ReviewWindow(DBConnector):
    def __init__(self, logged_in_user, set_id):
        super().__init__()

        self.review_window = ctk.CTk()
        self.review_window.title("Review")

        self.question_frame = ctk.CTkFrame(self.review_window, width=1000, height=600)
        self.answer_frame = ctk.CTkFrame(self.review_window, width=1000, height=600)
        self.question_button_frame = ctk.CTkFrame(self.review_window, width=1000, height=50)
        self.answer_button_frame = ctk.CTkFrame(self.review_window, width=1000, height=50)
        self.number_of_flashcards_left_frame = ctk.CTkFrame(self.review_window, width=1000, height=50)

        self.congratulations_frame = ctk.CTkFrame(self.review_window, width=1000, height=700)

        self.logged_in_user = logged_in_user
        self.set_id = set_id
        self.daily_new_card_limit = 20
        self.number_of_cards_learned_today = 0

        # uses linear queue data structure to sore flashcards
        self.flashcard_queue = Queue()
        self.add_flashcards_to_queue()

        self.set_dimensions()
        self.create_labels()

        if self.flashcard_queue.isEmpty():
            self.congratulations_frame.pack()
        else:
            self.new_card_count = 0
            self.learning_card_count = 0
            self.due_card_count = 0

            for flashcard in self.new_cards:
                self.new_card_count += 1

            for flashcard in self.due_cards:
                self.due_card_count += 1

            self.new_flashcard_count_label.configure(text=f"Number of new cards: {self.new_card_count}")
            self.learning_flashcard_count_label.configure(
                text=f"Number of cards still learning: {self.learning_card_count}")
            self.flashcards_to_review_count_label.configure(text=f"Number of cards to review: {self.due_card_count}")

            self.start_time = datetime.now()

            self.number_of_flashcards_left_frame.pack()
            self.question_frame.pack()
            self.question_button_frame.pack()

            self.create_buttons()
            self.create_textbox()

        self.review_window.mainloop()

    def set_dimensions(self):
        window_width = 1000
        window_height = 700
        x = (self.review_window.winfo_screenwidth() // 2) - (window_width // 2) + 55
        y = (self.review_window.winfo_screenheight() // 2) - (window_height // 2) - 35
        self.review_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.review_window.resizable(False, False)

    def create_buttons(self):
        self.show_answer = ctk.CTkButton(self.question_button_frame, text="Show answer", command=self.show_answer)
        self.show_answer.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.very_hard_button = ctk.CTkButton(self.answer_button_frame, text=" Very Hard", fg_color="#EE4B2B",
                                              command=self.very_hard,
                                              hover_color="#800020")
        self.very_hard_button.place(x=200, y=13)

        self.hard_button = ctk.CTkButton(self.answer_button_frame, text="Hard", fg_color="#E49B0F", command=self.hard,
                                         hover_color="#8B4000")
        self.hard_button.place(x=350, y=13)

        self.good_button = ctk.CTkButton(self.answer_button_frame, text="Good", fg_color="#4CBB17", command=self.good,
                                         hover_color="#355E3B")
        self.good_button.place(x=500, y=13)

        self.easy_button = ctk.CTkButton(self.answer_button_frame, text="Easy", command=self.easy)
        self.easy_button.place(x=650, y=13)

    def create_textbox(self):
        self.current_flashcard = self.flashcard_queue.dequeue()
        self.question = self.current_flashcard.get_question()
        self.answer = self.current_flashcard.get_answer()

        self.question_box = ctk.CTkTextbox(master=self.question_frame, width=950, height=550,
                                           font=("Arial", 26), fg_color="transparent", wrap="word")
        self.question_box.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        self.question_box.insert("0.0", self.question)

        self.answer_box = ctk.CTkTextbox(master=self.answer_frame, width=950, height=550,
                                         font=("Arial", 26), fg_color="transparent", wrap="word")
        self.answer_box.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        self.answer_box.insert("0.0", self.answer)

        self.question_box.configure(state="disabled")
        self.answer_box.configure(state="disabled")

    def add_flashcards_to_queue(self):
        self.new_cards = []
        self.due_cards = []

        self.get_cursor().execute("SELECT flashcards.card_id, question, answer FROM flashcards INNER JOIN sets ON flashcards.set_id = sets.set_id INNER JOIN decks ON decks.deck_id = sets.deck_id INNER JOIN users ON decks.user_id = users.user_id INNER JOIN reviews ON flashcards.card_id = reviews.card_id WHERE users.user_id = %s AND sets.set_id = %s AND reviews.repetitions = 0 LIMIT %s", (self.logged_in_user.get_user_id(), self.set_id, self.logged_in_user.get_daily_flashcard_limit()))
        new_flashcards = self.get_cursor().fetchall()

        self.get_cursor().execute("SELECT flashcards.card_id, question, answer FROM flashcards INNER JOIN sets ON flashcards.set_id = sets.set_id INNER JOIN decks ON decks.deck_id = sets.deck_id INNER JOIN users ON decks.user_id = users.user_id INNER JOIN reviews ON flashcards.card_id = reviews.card_id WHERE users.user_id = %s AND sets.set_id = %s AND (reviews.repetitions > 0 AND DATE(next_review_date) <= CURRENT_DATE)", (self.logged_in_user.get_user_id(), self.set_id))
        due_flashcards = self.get_cursor().fetchall()

        for flashcard in new_flashcards:
            flashcard_obj = Flashcard(flashcard[0], flashcard[1], flashcard[2])
            self.new_cards.append(flashcard_obj)

        for flashcard in due_flashcards:
            flashcard_obj = Flashcard(flashcard[0], flashcard[1], flashcard[2])
            self.due_cards.append(flashcard_obj)

        all_cards = self.new_cards + self.due_cards

        for flashcard in all_cards:
            self.flashcard_queue.enqueue(flashcard)

    def create_labels(self):
        self.congratulations_label = ctk.CTkLabel(self.congratulations_frame,
                                                  text="Congratulations, you have finished\n reviewing the flashcards\n for this set for today",
                                                  font=("Arial", 38))
        self.congratulations_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.new_flashcard_count_label = ctk.CTkLabel(self.number_of_flashcards_left_frame, font=("Arial", 16))
        self.new_flashcard_count_label.place(x=100, y=13)

        self.learning_flashcard_count_label = ctk.CTkLabel(self.number_of_flashcards_left_frame, font=("Arial", 16))
        self.learning_flashcard_count_label.place(x=380, y=13)

        self.flashcards_to_review_count_label = ctk.CTkLabel(self.number_of_flashcards_left_frame, font=("Arial", 16))
        self.flashcards_to_review_count_label.place(x=700, y=13)

    def show_answer(self):
        self.question_frame.forget()
        self.question_button_frame.forget()
        self.answer_frame.pack()
        self.answer_button_frame.pack()

    def move_to_next_card(self):
        self.question_box.configure(state="normal")
        self.answer_box.configure(state="normal")
        self.question_box.delete("0.0", "end")
        self.answer_box.delete("0.0", "end")

        self.end_time = datetime.now()
        duration_of_review = round((self.end_time - self.start_time).total_seconds())
        self.get_cursor().execute("UPDATE reviews SET review_duration = %s WHERE card_id = %s",
                                  (duration_of_review, self.current_flashcard.get_flashcard_id()))
        self.get_cursor().execute("SELECT study_time FROM flashcards WHERE card_id = %s",
                                  (self.current_flashcard.get_flashcard_id(),))

        new_study_time = self.get_cursor().fetchone()[0] + duration_of_review
        self.get_cursor().execute("UPDATE flashcards SET study_time = %s WHERE card_id = %s",
                                  (new_study_time, self.current_flashcard.get_flashcard_id()))

        if self.flashcard_queue.isEmpty() is not True:
            self.current_flashcard = self.flashcard_queue.dequeue()
            self.current_question = self.current_flashcard.get_question()
            self.current_answer = self.current_flashcard.get_answer()

            self.question_box.insert("0.0", self.current_question)
            self.answer_box.insert("0.0", self.current_answer)
            self.question_box.configure(state="disabled")
            self.answer_box.configure(state="disabled")
            self.answer_frame.forget()
            self.answer_button_frame.forget()
            self.question_frame.pack()
            self.question_button_frame.pack()
        else:
            self.question_frame.forget()
            self.question_button_frame.forget()
            self.answer_frame.forget()
            self.answer_button_frame.forget()
            self.congratulations_frame.pack()

        self.start_time = datetime.now()

    def very_hard(self):
        if self.current_flashcard.get_consecutive_correct() > 0:
            new_count = self.current_flashcard.get_consecutive_correct() - 1
            self.current_flashcard.set_consecutive_correct(new_count)

        date_and_time_reviewed = datetime.now()
        formatted_date_and_time_reviewed = date_and_time_reviewed.strftime("%Y-%m-%d %H:%M:%S")

        self.get_cursor().execute("SELECT repetitions FROM reviews WHERE card_id = %s",
                                  (self.current_flashcard.get_flashcard_id(),))
        repetitions = self.get_cursor().fetchone()

        if repetitions[0] == 0:
            if self.new_card_count > 0:
                self.new_card_count -= 1
                self.new_flashcard_count_label.configure(text=f"New cards: {self.new_card_count}")

                self.learning_card_count += 1
                self.learning_flashcard_count_label.configure(
                    text=f"Number of cards still learning: {self.learning_card_count}")
                self.current_flashcard.set_status(True)

            if self.current_flashcard.get_consecutive_correct() < 2:
                self.flashcard_queue.enqueue(self.current_flashcard)
        else:
            self.due_card_count -= 1
            self.flashcards_to_review_count_label.configure(text=f"Number of cards to review: {self.due_card_count}")

            self.get_cursor().execute(
                "SELECT easiness_factor, review_interval, last_review_date FROM reviews WHERE card_id = %s",
                (self.current_flashcard.get_flashcard_id(),))
            review_details = self.get_cursor().fetchone()
            current_easiness_factor = review_details[0]
            current_review_interval = review_details[1]
            last_review_date = review_details[2]

            new_easiness_factor = self.update_easiness_factor(current_easiness_factor, 0)
            new_review_interval = self.calculate_review_interval(current_review_interval, new_easiness_factor)
            next_review_date = self.calculate_next_review_date(last_review_date, new_review_interval)
            new_repetitions = repetitions[0] + 1

            self.get_cursor().execute(
                "UPDATE reviews SET repetitions = %s, response_quality = %s, easiness_factor = %s, review_interval = %s, next_review_date = %s, last_review_date = %s  WHERE card_id = %s",
                (new_repetitions, 0, new_easiness_factor, new_review_interval, next_review_date,
                 formatted_date_and_time_reviewed, self.current_flashcard.get_flashcard_id()))

        self.move_to_next_card()

    def hard(self):
        if self.current_flashcard.get_consecutive_correct() > 0:
            new_count = self.current_flashcard.get_consecutive_correct() - 1
            self.current_flashcard.set_consecutive_correct(new_count)

        date_and_time_reviewed = datetime.now()
        formatted_date_and_time_reviewed = date_and_time_reviewed.strftime("%Y-%m-%d %H:%M:%S")

        self.get_cursor().execute("SELECT repetitions FROM reviews WHERE card_id = %s",
                                  (self.current_flashcard.get_flashcard_id(),))
        repetitions = self.get_cursor().fetchone()

        if repetitions[0] == 0:
            if self.new_card_count > 0:
                self.new_card_count -= 1
                self.new_flashcard_count_label.configure(text=f"New cards: {self.new_card_count}")

                self.learning_card_count += 1
                self.learning_flashcard_count_label.configure(
                    text=f"Number of cards still learning: {self.learning_card_count}")
                self.current_flashcard.set_status(True)

            if self.current_flashcard.get_consecutive_correct() < 2:
                self.flashcard_queue.enqueue(self.current_flashcard)

        else:
            self.due_card_count -= 1
            self.flashcards_to_review_count_label.configure(text=f"Number of cards to review: {self.due_card_count}")

            self.get_cursor().execute(
                "SELECT easiness_factor, review_interval, last_review_date FROM reviews WHERE card_id = %s",
                (self.current_flashcard.get_flashcard_id(),))
            review_details = self.get_cursor().fetchone()
            current_easiness_factor = review_details[0]
            current_review_interval = review_details[1]
            last_review_date = review_details[2]

            new_easiness_factor = self.update_easiness_factor(current_easiness_factor, 2)
            new_review_interval = self.calculate_review_interval(current_review_interval, new_easiness_factor)
            next_review_date = self.calculate_next_review_date(last_review_date, new_review_interval)
            new_repetitions = repetitions[0] + 1

            self.get_cursor().execute(
                "UPDATE reviews SET repetitions = %s, response_quality = %s, easiness_factor = %s, review_interval = %s, next_review_date = %s, last_review_date = %s  WHERE card_id = %s",
                (new_repetitions, 2, new_easiness_factor, new_review_interval, next_review_date,
                 formatted_date_and_time_reviewed, self.current_flashcard.get_flashcard_id()))

        self.move_to_next_card()

    def good(self):
        new_count = self.current_flashcard.get_consecutive_correct() + 1
        self.current_flashcard.set_consecutive_correct(new_count)

        date_and_time_reviewed = datetime.now()
        formatted_date_and_time_reviewed = date_and_time_reviewed.strftime("%Y-%m-%d %H:%M:%S")

        self.get_cursor().execute("SELECT repetitions FROM reviews WHERE card_id = %s",
                                  (self.current_flashcard.get_flashcard_id(),))
        repetitions = self.get_cursor().fetchone()

        if repetitions[0] == 0:
            if self.new_card_count > 0:
                self.new_card_count -= 1
                self.new_flashcard_count_label.configure(text=f"New cards: {self.new_card_count}")

                self.learning_card_count += 1
                self.learning_flashcard_count_label.configure(
                    text=f"Number of cards still learning: {self.learning_card_count}")
                self.current_flashcard.set_status(True)

            if self.current_flashcard.get_consecutive_correct() < 2:
                self.flashcard_queue.enqueue(self.current_flashcard)

            elif self.current_flashcard.get_consecutive_correct() == 2:
                self.learning_card_count -= 1
                self.learning_flashcard_count_label.configure(
                    text=f"Number of cards still learning: {self.learning_card_count}")

                self.get_cursor().execute(
                    "SELECT easiness_factor, review_interval, last_review_date FROM reviews WHERE card_id = %s",
                    (self.current_flashcard.get_flashcard_id(),))

                review_details = self.get_cursor().fetchone()
                current_easiness_factor = review_details[0]
                current_review_interval = review_details[1]
                last_review_date = date_and_time_reviewed

                new_easiness_factor = self.update_easiness_factor(current_easiness_factor, 3)
                new_review_interval = self.calculate_review_interval(current_review_interval, new_easiness_factor)
                next_review_date = self.calculate_next_review_date(last_review_date, new_review_interval)
                new_repetitions = repetitions[0] + 1

                formatted_date_and_time_reviewed = date_and_time_reviewed.strftime("%Y-%m-%d %H:%M:%S")
                formatted_next_date_and_time_review = next_review_date.strftime("%Y-%m-%d %H:%M:%S")

                self.get_cursor().execute(
                    "UPDATE reviews SET repetitions = %s, response_quality = %s, easiness_factor = %s, review_interval = %s, next_review_date = %s, last_review_date = %s  WHERE card_id = %s",
                    (new_repetitions, 3, new_easiness_factor, new_review_interval, formatted_next_date_and_time_review,
                     formatted_date_and_time_reviewed, self.current_flashcard.get_flashcard_id()))

        else:
            self.due_card_count -= 1
            self.flashcards_to_review_count_label.configure(text=f"Number of cards to review: {self.due_card_count}")

            self.get_cursor().execute(
                "SELECT easiness_factor, review_interval, last_review_date FROM reviews WHERE card_id = %s",
                (self.current_flashcard.get_flashcard_id(),))
            review_details = self.get_cursor().fetchone()
            current_easiness_factor = review_details[0]
            current_review_interval = review_details[1]
            last_review_date = review_details[2]

            new_easiness_factor = self.update_easiness_factor(current_easiness_factor, 3)
            new_review_interval = self.calculate_review_interval(current_review_interval, new_easiness_factor)
            next_review_date = self.calculate_next_review_date(last_review_date, new_review_interval)
            new_repetitions = repetitions[0] + 1

            self.get_cursor().execute(
                "UPDATE reviews SET repetitions = %s, response_quality = %s, easiness_factor = %s, review_interval = %s, next_review_date = %s, last_review_date = %s  WHERE card_id = %s",
                (new_repetitions, 3, new_easiness_factor, new_review_interval, next_review_date,
                 formatted_date_and_time_reviewed, self.current_flashcard.get_flashcard_id()))

        self.move_to_next_card()

    def easy(self):
        new_count = self.current_flashcard.get_consecutive_correct() + 1
        self.current_flashcard.set_consecutive_correct(new_count)

        date_and_time_reviewed = datetime.now()
        formatted_date_and_time_reviewed = date_and_time_reviewed.strftime("%Y-%m-%d %H:%M:%S")

        self.get_cursor().execute("SELECT repetitions FROM reviews WHERE card_id = %s",
                                  (self.current_flashcard.get_flashcard_id(),))
        repetitions = self.get_cursor().fetchone()

        if repetitions[0] == 0:
            if self.new_card_count > 0:
                self.new_card_count -= 1
                self.new_flashcard_count_label.configure(text=f"New cards: {self.new_card_count}")

                self.learning_card_count += 1
                self.learning_flashcard_count_label.configure(
                    text=f"Number of cards still learning: {self.learning_card_count}")
                self.current_flashcard.set_status(True)

            if self.current_flashcard.get_consecutive_correct() < 2:
                self.flashcard_queue.enqueue(self.current_flashcard)

            elif self.current_flashcard.get_consecutive_correct() == 2:
                self.learning_card_count -= 1
                self.learning_flashcard_count_label.configure(
                    text=f"Number of cards still learning: {self.learning_card_count}")

                self.get_cursor().execute(
                    "SELECT easiness_factor, review_interval, last_review_date FROM reviews WHERE card_id = %s",
                    (self.current_flashcard.get_flashcard_id(),))

                review_details = self.get_cursor().fetchone()
                current_easiness_factor = review_details[0]
                current_review_interval = review_details[1]
                last_review_date = date_and_time_reviewed

                new_easiness_factor = self.update_easiness_factor(current_easiness_factor, 5)
                new_review_interval = self.calculate_review_interval(current_review_interval, new_easiness_factor)
                next_review_date = self.calculate_next_review_date(last_review_date, new_review_interval)
                new_repetitions = repetitions[0] + 1

                formatted_date_and_time_reviewed = date_and_time_reviewed.strftime("%Y-%m-%d %H:%M:%S")
                formatted_next_date_and_time_review = next_review_date.strftime("%Y-%m-%d %H:%M:%S")

                self.get_cursor().execute(
                    "UPDATE reviews SET repetitions = %s, response_quality = %s, easiness_factor = %s, review_interval = %s, next_review_date = %s, last_review_date = %s  WHERE card_id = %s",
                    (new_repetitions, 5, new_easiness_factor, new_review_interval, formatted_next_date_and_time_review,
                     formatted_date_and_time_reviewed, self.current_flashcard.get_flashcard_id()))

        else:
            self.due_card_count -= 1
            self.flashcards_to_review_count_label.configure(text=f"Number of cards to review: {self.due_card_count}")

            self.get_cursor().execute(
                "SELECT easiness_factor, review_interval, last_review_date FROM reviews WHERE card_id = %s",
                (self.current_flashcard.get_flashcard_id(),))
            review_details = self.get_cursor().fetchone()
            current_easiness_factor = review_details[0]
            current_review_interval = review_details[1]
            last_review_date = review_details[2]

            new_easiness_factor = self.update_easiness_factor(current_easiness_factor, 5)
            new_review_interval = self.calculate_review_interval(current_review_interval, new_easiness_factor)
            next_review_date = self.calculate_next_review_date(last_review_date, new_review_interval)
            new_repetitions = repetitions[0] + 1

            self.get_cursor().execute(
                "UPDATE reviews SET repetitions = %s, response_quality = %s, easiness_factor = %s, review_interval = %s, next_review_date = %s, last_review_date = %s  WHERE card_id = %s",
                (new_repetitions, 5, new_easiness_factor, new_review_interval, next_review_date,
                 formatted_date_and_time_reviewed, self.current_flashcard.get_flashcard_id()))

        self.move_to_next_card()

    #mathematical calculation which contribute to the spaced repetition scheduling

    #calculates the easiness factor based on response
    def update_easiness_factor(self, current_easiness_factor, quality_of_response):
        new_easiness_factor = current_easiness_factor - 0.8 + (0.28 * quality_of_response) - (
                    0.02 * quality_of_response ** 2)
        new_easiness_factor = max(1.3, new_easiness_factor)
        return new_easiness_factor

    # calculates next review interval
    def calculate_review_interval(self, current_interval, easiness_factor):
        if current_interval == 0:
            return 1
        elif current_interval == 1:
            return 3
        else:
            return round(current_interval * easiness_factor)

    # calculates next review date
    def calculate_next_review_date(self, last_review_date, interval):
        return last_review_date + timedelta(days=interval)

    def update_streak(self):
        today = datetime.now().date()
        yesterday = today - timedelta(days=1)

        self.get_cursor().execute(
            "SELECT current_streak, longest_streak, DATE(last_streak_update) FROM users WHERE user_id = %s",
            (self.logged_in_user.get_user_id(),))
        result = self.get_cursor().fetchone()
        current_streak = result[0]
        longest_streak = result[1]
        last_streak_update_str = str(result[2])

        if last_streak_update_str is not None:
            last_streak_update = datetime.strptime(last_streak_update_str, "%Y-%m-%d").date()
        else:
            last_streak_update = None

        if last_streak_update == yesterday:
            current_streak += 1
        elif last_streak_update and last_streak_update < yesterday:
            current_streak = 0
        elif last_streak_update is None:
            current_streak = 1

        if current_streak > longest_streak:
            longest_streak = current_streak

        formatted_last_streak_update = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.get_cursor().execute(
            "UPDATE users SET current_streak = %s, longest_streak = %s, last_streak_update = %s WHERE user_id = %s",
            (current_streak, longest_streak, formatted_last_streak_update, self.logged_in_user.get_user_id()))


if __name__ == '__main__':
    app = App()

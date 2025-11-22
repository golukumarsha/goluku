import streamlit as st
import json
import random
import string
from pathlib import Path


class Bank:
    database = "database.json"
    data = []

    # Load Database
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            data = []
    except Exception as err:
        st.error(f"Error loading database: {err}")

    @classmethod
    def __update(cls):
        """Update the JSON database."""
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(cls.data, indent=4))

    @staticmethod
    def __accountNo():
        """Generate random account number."""
        alpha = random.choices(string.ascii_letters, k=5)
        digits = random.choices(string.digits, k=4)
        acc = alpha + digits
        random.shuffle(acc)
        return "".join(acc)

    def create_account(self, name, email, phone, pin):
        """Create new bank account."""

        d = {
            "name": name,
            "email": email,
            "phone no.": phone,
            "pin": pin,
            "Account no.": Bank.__accountNo(),
            "Balance": 0
        }

        Bank.data.append(d)
        Bank.__update()

        return d["Account no."]

    def find_user(self, accNo, pin):
        """Helper: Retrieve user."""
        users = [i for i in Bank.data if i["Account no."]
                 == accNo and i["pin"] == pin]
        return users[0] if users else None

    def deposit(self, accNo, pin, amount):
        user = self.find_user(accNo, pin)
        if not user:
            return False, "User not found"

        if amount <= 0:
            return False, "Invalid amount"

        user["Balance"] += amount
        Bank.__update()
        return True, "Amount deposited"

    def withdraw(self, accNo, pin, amount):
        user = self.find_user(accNo, pin)
        if not user:
            return False, "User not found"

        if amount <= 0:
            return False, "Invalid amount"

        if amount > user["Balance"]:
            return False, "Not enough balance"

        user["Balance"] -= amount
        Bank.__update()
        return True, "Amount withdrawn"

    def details(self, accNo, pin):
        return self.find_user(accNo, pin)

    def update_details(self, accNo, pin, name, email, phone, new_pin):
        user = self.find_user(accNo, pin)
        if not user:
            return False, "User not found"

        if name:
            user["name"] = name
        if email:
            user["email"] = email
        if phone:
            user["phone no."] = phone
        if new_pin:
            user["pin"] = new_pin

        Bank.__update()
        return True, "Details updated!"

    def delete_account(self, accNo, pin):
        user = self.find_user(accNo, pin)
        if not user:
            return False, "User not found"

        Bank.data.remove(user)
        Bank.__update()
        return True, "Account deleted!"


# -------------------------------------
# STREAMLIT UI
# -------------------------------------

st.title("🏦 Bank Management System (Streamlit Version)")
st.write("---")

bank = Bank()

menu = st.sidebar.selectbox(
    "Select Option",
    ["Create Account", "Deposit Money", "Withdraw Money",
     "Account Details", "Update Details", "Delete Account"]
)

# -----------------------------------------
# 1. CREATE ACCOUNT
# -----------------------------------------
if menu == "Create Account":
    st.subheader("📝 Create New Account")

    name = st.text_input("Enter Name")
    email = st.text_input("Enter Email")
    phone = st.text_input("Enter Phone No.")
    pin = st.text_input("Enter 4-digit PIN", type="password")

    if st.button("Create Account"):
        if not (name and email and phone and pin):
            st.error("All fields are required")
        elif len(phone) != 10 or not phone.isdigit():
            st.error("Invalid phone number")
        elif len(pin) != 4 or not pin.isdigit():
            st.error("PIN must be 4 digits")
        else:
            acc = bank.create_account(name, email, phone, int(pin))
            st.success(f"Account created successfully!")
            st.info(f"Your Account Number is: **{acc}**")

# -----------------------------------------
# 2. DEPOSIT MONEY
# -----------------------------------------
if menu == "Deposit Money":
    st.subheader("💰 Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        ok, msg = bank.deposit(acc, int(pin), int(amount))
        if ok:
            st.success(msg)
        else:
            st.error(msg)

# -----------------------------------------
# 3. WITHDRAW MONEY
# -----------------------------------------
if menu == "Withdraw Money":
    st.subheader("🏧 Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        ok, msg = bank.withdraw(acc, int(pin), int(amount))
        if ok:
            st.success(msg)
        else:
            st.error(msg)

# -----------------------------------------
# 4. ACCOUNT DETAILS
# -----------------------------------------
if menu == "Account Details":
    st.subheader("📄 Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show Details"):
        user = bank.details(acc, int(pin))
        if not user:
            st.error("User not found")
        else:
            st.json(user)

# -----------------------------------------
# 5. UPDATE DETAILS
# -----------------------------------------
if menu == "Update Details":
    st.subheader("✏️ Update Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    new_name = st.text_input("New Name (optional)")
    new_email = st.text_input("New Email (optional)")
    new_phone = st.text_input("New Phone (optional)")
    new_pin = st.text_input("New PIN (optional)", type="password")

    if st.button("Update"):
        ok, msg = bank.update_details(
            acc, int(pin), new_name, new_email, new_phone, new_pin)
        if ok:
            st.success(msg)
        else:
            st.error(msg)

# -----------------------------------------
# 6. DELETE ACCOUNT
# -----------------------------------------
if menu == "Delete Account":
    st.subheader("❌ Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete Account"):
        ok, msg = bank.delete_account(acc, int(pin))
        if ok:
            st.success(msg)
        else:
            st.error(msg)

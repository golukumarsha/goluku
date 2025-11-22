import streamlit as st
import json
import random
import string
from pathlib import Path

# ============================
#       BANK CLASS
# ============================


class Bank:
    database = "database.json"
    data = []

    # Load database
    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                data = json.load(fs)
        else:
            data = []
            with open(database, "w") as fs:
                json.dump(data, fs)
    except Exception as e:
        st.error(f"Database loading error: {e}")
        data = []

    # Update JSON file
    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    # Generate account number
    @staticmethod
    def __accountNo():
        letters = random.choices(string.ascii_uppercase, k=3)
        digits = random.choices(string.digits, k=7)
        account = letters + digits
        random.shuffle(account)
        return "".join(account)

    # ============================
    #  Create Account
    # ============================
    def create_account(self):
        st.title("Create New Account")
        with st.form("create_form"):
            name = st.text_input("Full Name")
            email = st.text_input("Email")
            phone = st.text_input("Phone Number")
            pin = st.text_input("PIN (4 digits)", type="password")

            btn = st.form_submit_button("Create Account")

        if btn:
            if not name or not email or not phone or not pin:
                st.error("All fields are required!")
                return

            if len(pin) != 4 or not pin.isdigit():
                st.error("PIN must be 4 digits!")
                return

            if len(phone) != 10 or not phone.isdigit():
                st.error("Phone number must be 10 digits!")
                return

            acc_no = Bank.__accountNo()
            new_user = {
                "name": name,
                "email": email,
                "phone": phone,
                "pin": pin,
                "Account No.": acc_no,
                "balance": 0
            }

            Bank.data.append(new_user)
            Bank.__update()

            st.success("Account created successfully!")
            st.info(f"Your Account Number: **{acc_no}**")

    # ============================
    #  Deposit Money
    # ============================
    def deposit_money(self):
        st.title("Deposit Money")
        with st.form("deposit_form"):
            acc = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            amount = st.number_input("Amount", min_value=1, max_value=10000)

            btn = st.form_submit_button("Deposit")

        if btn:
            user = self.__validate_user(acc, pin)
            if not user:
                return

            user["balance"] += amount
            Bank.__update()
            st.success(f"₹{amount} deposited successfully!")
            st.info(f"New Balance: ₹{user['balance']}")

    # ============================
    #  Withdraw Money
    # ============================
    def withdraw_money(self):
        st.title("Withdraw Money")
        with st.form("withdraw_form"):
            acc = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            amount = st.number_input("Amount", min_value=1, max_value=10000)

            btn = st.form_submit_button("Withdraw")

        if btn:
            user = self.__validate_user(acc, pin)
            if not user:
                return

            if user["balance"] < amount:
                st.error("Insufficient balance!")
                return

            user["balance"] -= amount
            Bank.__update()
            st.success(f"₹{amount} withdrawn successfully!")
            st.info(f"Remaining Balance: ₹{user['balance']}")

    # ============================
    #  Check Balance
    # ============================
    def check_balance(self):
        st.title("Check Balance")

        with st.form("balance_form"):
            acc = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            btn = st.form_submit_button("Check")

        if btn:
            user = self.__validate_user(acc, pin)
            if user:
                st.success(f"Your Balance: ₹{user['balance']}")

    # ============================
    #  Account Details
    # ============================
    def details(self):
        st.title("Account Details")

        with st.form("details_form"):
            acc = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            btn = st.form_submit_button("View Details")

        if btn:
            user = self.__validate_user(acc, pin)
            if user:
                st.subheader("Account Information")
                st.write(f"**Name:** {user['name']}")
                st.write(f"**Email:** {user['email']}")
                st.write(f"**Phone:** {user['phone']}")
                st.write(f"**Account Number:** {user['Account No.']}")
                st.write(f"**Balance:** ₹{user['balance']}")

    # ============================
    #  Update Details
    # ============================
    def update_details(self):
        st.title("Update Account Details")

        with st.form("update_form"):
            acc = st.text_input("Account Number")
            pin = st.text_input("Current PIN", type="password")

            new_name = st.text_input("New Name")
            new_email = st.text_input("New Email")
            new_phone = st.text_input("New Phone Number")
            new_pin = st.text_input("New PIN (4 digits)", type="password")

            btn = st.form_submit_button("Update")

        if btn:
            user = self.__validate_user(acc, pin)
            if not user:
                return

            if new_name:
                user["name"] = new_name
            if new_email:
                user["email"] = new_email
            if new_phone:
                if len(new_phone) == 10 and new_phone.isdigit():
                    user["phone"] = new_phone
                else:
                    st.error("Invalid phone! Not updated.")
            if new_pin:
                if len(new_pin) == 4 and new_pin.isdigit():
                    user["pin"] = new_pin
                else:
                    st.error("Invalid PIN!")

            Bank.__update()
            st.success("Details updated successfully!")

    # ============================
    #  Delete Account
    # ============================
    def delete_user(self):
        st.title("Delete Account")

        with st.form("delete_form"):
            acc = st.text_input("Account Number")
            pin = st.text_input("PIN", type="password")
            confirm = st.checkbox("I understand this action is permanent.")
            btn = st.form_submit_button("Delete Account")

        if btn:
            if not confirm:
                st.error("Please confirm deletion!")
                return

            for u in Bank.data:
                if u["Account No."] == acc and u["pin"] == pin:
                    Bank.data.remove(u)
                    Bank.__update()
                    st.success("Account deleted successfully!")
                    return

            st.error("Invalid credentials!")

    # ============================
    #  Helper Function
    # ============================
    def __validate_user(self, acc, pin):
        for i in Bank.data:
            if i["Account No."] == acc and i["pin"] == pin:
                return i
        st.error("Invalid account number or PIN!")
        return None


# ============================
#       MAIN STREAMLIT APP
# ============================

def main():
    st.sidebar.title("🏦 Banking System")

    bank = Bank()

    menu = st.sidebar.radio(
        "Choose an option:",
        (
            "Create Account",
            "Deposit Money",
            "Withdraw Money",
            "Check Balance",
            "Account Details",
            "Update Details",
            "Delete Account"
        )
    )

    if menu == "Create Account":
        bank.create_account()
    elif menu == "Deposit Money":
        bank.deposit_money()
    elif menu == "Withdraw Money":
        bank.withdraw_money()
    elif menu == "Check Balance":
        bank.check_balance()
    elif menu == "Account Details":
        bank.details()
    elif menu == "Update Details":
        bank.update_details()
    elif menu == "Delete Account":
        bank.delete_user()


if __name__ == "__main__":
    main()

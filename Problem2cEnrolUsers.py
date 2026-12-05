"""
Celina Yang - 101299938

Problem 2c

Enrol the sample of justInvest users into the password file.
"""


from Problem1c import UserType
from Problem2c import add_record

# the provided sample users
SAMPLE_USERS = [
    ("SashaKim", "tOQ!G1772i", UserType.CLIENT),
    ("EmeryBlake", "91L@b%R73", UserType.CLIENT),
    ("NoorAbbasi", "F3w7@9w&2", UserType.PREMIUM_CLIENT),
    ("ZuriAdebayo", "JhL#54Wx8$", UserType.PREMIUM_CLIENT),
    ("MikaelChen", "O5Q6#tf!2w", UserType.FINANCIAL_ADVISOR),
    ("JordanRiley", "GZ#85fv%x", UserType.FINANCIAL_ADVISOR),
    ("EllisNakamura", "8NO*bX6@f", UserType.FINANCIAL_PLANNER),
    ("HarperDiaz", "Bt$65!Gu8", UserType.FINANCIAL_PLANNER),
    ("AlexHayes", "30&Lg#WZ8", UserType.TELLER),
    ("AdairPatel", "40!TP@uar6", UserType.TELLER)
]

# add each sample user to the password file
def main():
    for username, password, user_type in SAMPLE_USERS:
        try:
            add_record(username, password, user_type)
            print(f"enrolled {username} ({user_type.get_name()})")
        except ValueError as e:
            if str(e) == "username already exists":
                print(f"{username} is already enrolled")
            else:
                print("error enrolling user")
    print("done")

if __name__ == "__main__":
    main()
user_name = input("What is your name: ").strip().title()
user_country = input("Which country are you from: ").strip().title()
user_age = int(input("How old are you: "))
user_gpa = float(input("What is your GPA: "))
border = "=" * 35
print(f"{border}\n")
print(
        f"Name: {user_name}\n"
        f"Country: {user_country}\n"
        f"Age: {user_age}\n"
        f"GPA: {user_gpa}"
        )
print(f"\n{border}")

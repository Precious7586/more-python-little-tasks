password = input("Please enter your secret password: ")
password = password.strip()

very_fst_letter = password[0]
very_lst_letter = password[-1]

print(f"password hint: It should start with {very_fst_letter.upper()} and ends with {very_lst_letter.upper()}")
from datetime import date

print("Podaj imię odbiorcy")
receiver_name = input()

print("Podaj rok urodzenia odbiorcy")
receiver_year = int(input())

print("Podaj spersonalizowaną wiadomość")
message = input()

print("Podaj imię nadawcy")
sender_name = input()

print("""
{}, wszystkiego najlepszego z okazji {} urodzin!\n\n{}\n\n{}
""".format(receiver_name,date.today().year - receiver_year,message,
           sender_name))

#To prompt user to input status and name.
def main():
    status = input("Are you an admin (Y/N): ").upper()
    name = input("Please enter your name: ").upper()

    #To call the check function
    check (status, name)

#To check if the user is an administrator base on the status enter.
def check(s, n):
    if s == "Y":
        if n == "JOHN" or n == "ADAM" or n == "EVE":
            print("Welcome administrator!!!")
        else:
            print("You are not an administrator!!!")

    else:
        print("Welcome member, how can I help you?")

#To call the function main or else the program won't work.
main()
import signup
import signin
prompt = input(
    "Welcome! Are you a new user or already have an account? Type new for new user, old for signing in: ")
if prompt.lower() == "new":
    signup.signup()
    print("Now you can login to your account")
elif prompt.lower() == "old":
    success = signin.signin()
    if success == True:
        print("Success!")

    else:
        print("Sign in Faliure. Either email or password is incorrect. Please consider creating a new account")

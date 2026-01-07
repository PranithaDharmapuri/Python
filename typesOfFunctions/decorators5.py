# Authentication decorator

def login(func):
    def wrapper(user):
        if user=="pranitha":
            return func(user)
        else:
            print(f"Access denaied for {user}")
            
    return wrapper

@login
def dashboard(user):
    print(f"Welcome: {user}")
    
dashboard("pranitha")

dashboard("Nitha") 
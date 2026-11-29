
def validate_choose():
    choose = "j"
    while not choose.lower() == "d" and not choose.lower() == "s":
        choose = input("Draw or stand? [d/s]: ")
    return choose.lower() 

             

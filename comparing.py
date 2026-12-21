#strip is used to reduce the space from starting and ending string
#if you want to reduce only starting space then use lstrip() and if you want to reduce only ending space then use rstrip()
name= "  shivam nangare patil  "
if name.strip() == "shivam nangare patil":
    print("true")

else:
    print("false")                                   
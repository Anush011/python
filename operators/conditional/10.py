# letter = '''
# Dear <|NAME|> You are selected!
# Have a great day ahead!
# Thanks and regards
# pninfosys <|NAME|>

# Date: <|DATE|> 

# '''
# name = input("Enter your name\n")
# date = input("Enter Date\n")

# letter = letter.replace("<|NAME|>",name)
# letter = letter.replace("<|DATE|>",date)
# print(letter)

name = input("Enter your name:")
p = input("Enter physics marks:")
c = input("Enter chemistry marks:")
m = input("Enter math marks")
marksheet = '''Name: <|name|>

       Marksheet
-----------------------
physics   |<|p|>
chemistry |<|c|>
maths     |<|m|>
'''
marksheet = marksheet.replace("<|p|>",p)
marksheet = marksheet.replace("<|c|>",c)
marksheet = marksheet.replace("<|m|>",m)
marksheet = marksheet.replace("<|name|>",name)
print(marksheet)
print("Total.    |",int(p)+int(c)+int(m))
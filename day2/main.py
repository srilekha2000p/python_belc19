from utils.file_utlls import read_txt,write_txt,read_json,write_to_json,read_csv,write_to_csv
from utils.math_utils import divide
content=read_txt("./files/hello.txt")
print(content)

write_txt("./files/hello.txt", "\nBye!")

users=read_json("./files/users.json")
print(users)
users.append({"name":"Rana",
   "age":28,
   "email":"rana.daagubati@gmail.com"})
write_to_json("./files/users.json",users)

read_csv("./files/user_details.csv")
field_names=["name","age","email"]
new_user_details={"name":"Rambo","age":30,"email":"rambo.gini2@gmail.com"}
write_to_csv("./files/user_details.csv",field_names,new_user_details)


try:
    div_output=divide(5,0)
    print(div_output)
except ZeroDivisionError:
    print("Do not use 0 in b variable")
except:
    print("An error occurred. Please check")
finally:
    print("Code execution completed")
customer = {
    "name": "John Smith",
    "age": 30,
    "is_verified": True
}
customer["name"] = "Jane Smith" 

print(customer["name"])
# print(customer["birthdate"])  # KeyError
print(customer.get("birthdate"))  # returns None
print(customer.get("birthdate", "Jan 1, 1980"))  # returns

customer["adult"] = True
print(customer) #{'name': 'Jane Smith', 'age': 30, 'is_verified': True, 'adult': True}

# JavaScript equivalent:
# // let customer = {
# //     name: "John Smith",
# //     age: 30,
# //     isVerified: true
# // };
# // console.log(customer.name);

# C++ equivalent:
# // #include <iostream>
# // #include <string>
# // #include <unordered_map>
# // using namespace std;
# // int main() {
# //     unordered_map<string, string> customer;
# //     customer["name"] = "John Smith";
# //     customer["age"] = "30";
# //     customer["is_verified"] = "true";
# //     cout << customer["name"] << endl;
# // }



# FUNCTIONS

def greet_user(name):
    print(f'Hi {name}')
          
greet_user("John")
is_hot = True
is_cold = False

if is_hot:
    print("It's a hot day")
    print("Drink plenty of water")
elif is_cold:
    print("It's a cold day")
    print("Wear warm clothes")  
else:
    print("It's a lovely day")
print("Enjoy your day")

# JavaScript equivalent:
# // const isHot = true; 
# // const isCold = false;
# // if (isHot) {
# //     console.log("It's a hot day");
# //     console.log("Drink plenty of water");
# // } else if (isCold)     {
# //     console.log("It's a cold day");
# //     console.log("Wear warm clothes");
# // } else {
# //     console.log("It's a lovely day");
# // }
# // console.log("Enjoy your day");

# C++ equivalent:
# // #include <iostream>    '
# // using namespace std;
# // int main() {
# //     bool is_hot = true;
# //     bool is_cold = false;
# //     if (is_hot) {
# //         cout << "It's a hot day" << endl;
# //         cout << "Drink plenty of water" << endl;
# //     } else if (is_cold) {
# //         cout << "It's a cold day" << endl;
# //         cout << "Wear warm clothes" << endl;
# //     } else {
# //         cout << "It's a lovely day" << endl;
# //     }
# //     cout << "Enjoy your day" << endl;
# // }


price = 1000000
has_good_credit = True
if has_good_credit:
    down_payment = 0.1 * price
else:
    down_payment = 0.2 * price
print(f"Down payment: {down_payment}")

has_high_income = False
has_criminal_record = True

if has_high_income and has_good_credit:
    print("Eligible for high loan")  
if has_high_income or has_good_credit:
    print("Eligible for loan")
if has_good_credit and not has_criminal_record:
    print("Eligible for special loan")

temp=30 
if temp>10 and temp<30:
    print("The weather is good today")
elif temp==10 or temp>=30:
    print("The weather is bad today")
else :
    print("idc") 

    
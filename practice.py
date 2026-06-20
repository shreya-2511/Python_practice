# weight =input("Your weight?" )
# type = input("(in pounds(P)) or (in kg(K))?" )

# if type=='K' or type=='k': 
#     weight_kg = float(weight) * 0.45
#     print(f"You are {weight_kg} kg")
# elif type=='P' or type=='p':
#     weight_lb = float(weight) / 0.45
#     print("You are " + str(weight_lb) + " pounds")
# else:
#     print("Invalid input")

numbers = [5,2,5,2,2]
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

for i in numbers:
    print('X'*i)
     
i = 1
while i < 5:
 print(i)
 i += 1


# JavaScript equivalent:
# // let numbers = [5, 2, 5, 2, 2];
# // let matrix = [
# //     [1, 2, 3],
# //     [4, 5, 6], 
# //     [7, 8, 9]
# // ];


#C++ equivalent:
# // #include <bits/stdc++.h>
# // using namespace std;   
# // int main() {
# //     vector<int> numbers = {5, 2, 5, 2, 2};
# //     vector<vector<int>> matrix = {
# //         {1, 2, 3},
# //         {4, 5, 6},
# //         {7, 8, 9}
# //     }; 



# LISTs 

numbers = [1, 2, 3, 4, 5]
numbers[0] # returns the first item
numbers[1] # returns the second item
numbers[-1] # returns the first item from the end
numbers[-2] # returns the second item from the end
numbers.append(6) # adds 6 to the end
numbers.insert(3, 6) # adds 6 at index position of 3
numbers.remove(6) # removes 6
numbers.pop() # removes the last item
numbers.index(3) # returns the index of first occurrence of 3
numbers.sort() # sorts the list
numbers.reverse() # reverses the list
numbers.copy() # returns a copy of the list
numbers.count(5) # returns the count of 5 in the list
numbers.clear() # removes all the items

# JavaScript equivalent:
# // let numbers = [1, 2, 3, 4, 5];
# // console.log(numbers[0]);
# // console.log(numbers[1]);
# // console.log(numbers[numbers.length - 1]);
# // console.log(numbers[numbers.length - 2]);
# // numbers.push(6);
# // numbers.unshift(6);   # adds 6 at the start
# // numbers.splice(numbers.indexOf(6), 1);
# // numbers.pop();
# // numbers.length = 0;
# // console.log(numbers.indexOf(8));
# // numbers.sort();
# // numbers.reverse();
# // let copy = numbers.slice();
# // console.log(numbers.filter(num => num === 5).length);

# C++ equivalent:
# // #include <iostream>
# // #include <vector>
# // #include <algorithm>
# // using namespace std;
# // int main() {
# //     vector<int> numbers = {1, 2, 3, 4, 5};
# //     cout << numbers[0] << endl;
# //     cout << numbers[1] << endl;
# //     cout << numbers[numbers.size() - 1] << endl;
# //     cout << numbers[numbers.size() - 2] << endl;
# //     numbers.push_back(6);
# //     numbers.insert(numbers.begin() + 3, 6);
# //     numbers.erase(remove(numbers.begin(), numbers.end(), 6), numbers.end());
# //     numbers.pop_back();
# //     numbers.clear();
# //     auto it = find(numbers.begin(), numbers.end(), 8);
# //     if (it != numbers.end()) {
# //         cout << distance(numbers.begin(), it) << endl;
# //     }
# //     sort(numbers.begin(), numbers.end());
# //     reverse(numbers.begin(), numbers.end());
# //     vector<int> copy = numbers;
# //     cout << count(numbers.begin(), numbers.end(), 5) << endl;


# TUPLEs
coordinates = (1, 2, 3, 4)
x = coordinates[0]
y = coordinates[1]
z = coordinates[2]
w = coordinates[3]
x, y, z, w = coordinates

nums = [(1, 2), (3, 4), (5, 6)]
a, b, c = nums
print(a)  # (1, 2)
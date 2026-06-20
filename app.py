# ...existing code...

print("Hello ")
print('o---')

# Print 10 asterisks in Python (no explicit loop)
print('*' * 10)  # Python: '*' * 10 -> **********

# JAVA SCRIPT EQUIVALENT:
# console.log('*'.repeat(10));       // **********
# older JS trick:
# console.log(Array(11).join('*')); // **********

# C++ EQUIVALENT:
# #include <iostream>
# #include <string>
# int main() {
#     std::cout << std::string(10, '*') << '\n'; // **********
#     return 0;
# }

# ...existing code...
price = 10  #int
price = 2   # Reassigned
rating = 4.9  #float
name = "John Smith"  #string
is_published = True  #boolean  #python uses True/False instead of true/false 
print(price)


# input
# name=input("What is your name? ")  # always returns a string
# color=input("What is your favorite color? ")
# print(name + " likes " + color)

# type conversion
"""
app.py
This Python file now contains JavaScript and C++ equivalents (as comments)
for the Python snippets below. The commented JS/C++ lines are examples only.
"""

# Basic prints
print("Hello ")
print('o---')

# Print 10 asterisks in Python (no explicit loop)
print('*' * 10)  # **********

# JavaScript equivalent (commented):
# // Print 10 asterisks
# console.log('*'.repeat(10));       // **********
# // Older JS trick (pre-ES6)
# console.log(Array(11).join('*')); // **********

# C++ equivalent (commented):
# // #include <iostream>
# // #include <string>
# // int main() {
# //     std::cout << std::string(10, '*') << '\n'; // **********
# //     return 0;
# // }


# Variables and types
price = 10  # int
price = 2   # reassigned
rating = 4.9  # float
name = "John Smith"  # string
is_published = True  # boolean (Python uses True/False)
print(price)

# JavaScript equivalent:
# // let price = 10;
# // price = 2;
# // const rating = 4.9;
# // const name = "John Smith";
# // const isPublished = true;
# // console.log(price);

# C++ equivalent:
# // #include <iostream>
# // using namespace std;
# // int main() {
# //     int price = 10;
# //     price = 2;
# //     double rating = 4.9;
# //     string name = "John Smith";
# //     bool is_published = true;
# //     cout << price << '\n';
# // }


# Input (commented out by default so running this file is non-interactive)
# name = input("What is your name? ")  # always returns a string
# color = input("What is your favorite color? ")
# print(name + " likes " + color)

# JavaScript equivalent (browser/Node):
# // const readline = require('readline-sync');
# // const name = readline.question('What is your name? ');
# // const color = readline.question('What is your favorite color? ');
# // console.log(`${name} likes ${color}`);

# C++ equivalent (interactive):
# // #include <iostream>
# // #include <string>
# // using namespace std;
# // int main() {
# //     string name, color;
# //     cout << "What is your name? ";
# //     getline(cin, name);
# //     cout << "What is your favorite color? ";
# //     getline(cin, color);
# //     cout << name << " likes " << color << endl;
# // }


# Type conversion example (commented)
# birth_year = input("Birth year: ")
# print(type(birth_year))  # str
# age = 2025 - int(birth_year)
# print(age)
# print("Your age is: " + str(age))

# JavaScript equivalent:
# // const birthYear = readline.question('Birth year: ');
# // console.log(typeof birthYear); // 'string'
# // const age = 2025 - Number(birthYear);
# // console.log(age);
# // console.log('Your age is: ' + String(age));

# C++ equivalent:
# // #include <iostream>
# // #include <string>
# // int main() {
# //     std::string birth_year;
# //     std::getline(std::cin, birth_year);
# //     int age = 2025 - std::stoi(birth_year);
# //     std::cout << age << std::endl;
# // }


# String operations
course = "Python for Beginners"
print(course[0])      # first character
print(course[-1])     # last character (Python supports negative indices)
print(course[0:3])    # slice 0..2
print(course[1:])     # from index 1 to end
print(course[:5])     # start..4
print(course[:])      # whole string
print(course)
another = course[:]   # copy

print(len(course))
course.upper()        # returns uppercase copy (not stored)
print(course.find('y') )     # index of first 'y' or -1
print(course.find('yth') )   # index of substring 'yth' or -1    
print(course.replace('Beginners', 'Absolute Beginners'))
print('Python' in course)  # True/False

first = "John"
last = "Smith"
full = first + " " + '[' + last + ']'
msg = f'{first} [{last}]'
print(full)
print(msg)

# JavaScript equivalents:
# // let course = "Python for Beginners";
# // console.log(course[0]);
# // console.log(course[course.length - 1]);
# // console.log(course.substring(0, 3));
# // console.log(course.substring(0));
# // console.log(course.slice(1, 5));
# // console.log(course.slice(-1));
# // console.log(course.length);
# // let another = course.slice();
# // console.log(course.toUpperCase());
# // console.log(course.indexOf('y'));
# // console.log(course.replace('Beginners', 'Absolute Beginners'));
# // let first = 'John', last = 'Smith';
# // let full = first + ' [' + last + ']';
# // let msg = `${first} [${last}]`;

# C++ equivalents (commented):
# // #include <iostream>
# // #include <string>
# // using namespace std;
# // int main() {
# //     string course = "Python for Beginners";
# //     cout << course << '\n';
# //     cout << course[0] << '\n';
# //     cout << course.back() << '\n';
# //     cout << course.substr(0, 3) << '\n';
# //     cout << course.substr(1) << '\n';
# //     cout << course.substr(0, 5) << '\n';
# //     cout << course.size() << '\n';
# //     cout << string("John") + " [" + string("Smith") + "]" << '\n';
# // }


# Notes / edge cases
# - In Python, '*' * 0 -> '' and '*' * negative -> '' (no exception).
# - In JavaScript, String.prototype.repeat throws RangeError for negative or Infinity counts.
# - In C++, std::string(count, ch) will attempt allocation and can throw std::bad_alloc for huge counts.
# - For Unicode (emoji / grapheme clusters), simple repetition duplicates code units; for grapheme-aware repetition you need a library.



#ARITHMETIC OPERATORS IN PYTHON

print(10 + 3.1)   # Addition
print(10 - 3)   # Subtraction
print(10 * 3)   # Multiplication
print(10 / 3)   # Division (float)
print(10 // 3.2)  # Floor Division
print(10 % 3)   # Modulus
print(10 ** 3)  # Exponentiation
x=10
x += 3
print(x)  # Augmented Assignment
x = 10+3*2**3
print(x)
print(round(2.7))  # Rounding   3
print(round(2.5))  # Rounding   2
print(round(2.9))  # Rounding   3
print(abs(-2.9))   # Absolute value
print(-abs(x))     # Absolute value
print(abs(3+4j))   # 5.0  (magnitude of complex)



import math
print(math.ceil(2.1))  # Ceiling   3
print(math.floor(2.9)) # Floor     2 
print(math.sqrt(16))   # Square root  4.0
print(math.pow(3,4))  # Power        81.0
print(math.log2(8))   # Log base 2   3.0
print(math.fabs(-5.5))  # Absolute value  5.5
# math.fabs(3+4j)   # TypeError: can't convert complex to float
print(math.factorial(5)) # Factorial     120
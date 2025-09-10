import math
import os
      #### variable for city information ####
print("PROBLEM 1")
print("")
city_name = "Benin city"
population = 114188
is_capital = False
cordinate = ("latitude : 6.350°", "longitude : 5.6037° E")
Area = 1000
population_Density = population/Area

  ### output ###
print(f"City : {city_name} ", type(city_name))
print(f"Estimated population :{population} " ,type(population))
print(f"is capital : {is_capital}",type(is_capital))
print(f"cordinates : {cordinate}",type(cordinate))
print(f"population density = {population_Density},people per km²")

   ### list and basic operation ###
print("PROBLEM 2")
cities = ["Lagos","Abuja","kano","Ibadan","port Harcourt"]

## add Benin city to the end of the list##
print("")
cities.append("Benin")
print(cities)

### insert Kaduna at position 2 ###
print("")
cities.insert(1,"Kaduna")
print(cities)

## print the length of the list ###
print("")
print(len(cities))

## remove kano from the list
cities.remove("kano")

## print the cities in alphabeltical order ###
print("")
for i in sorted(cities):
    print(i)

###print every second city using slicing ###
print("")
for i in cities[1::2]:
    print(i)

print("PROBLEM 3")
####problem 3###
### create a dictionary called city_data ###
print("")
city_data = {'lagos':{"population":15000000, "region": "Southwest"},
             "Abuja":{"population":3000000, "region": "Nort central"},
             "Kano":{"population" :4000000, "region": "Northwest"}}
print(city_data)

###add Enugun to the city_data##
print('')
city_data["Enugun"] = {"population":722000,"region" : "Southeast"}
print(city_data)

## update lagos population to 16000000
print("")
city_data.update({"lagos":{"population":16000000,"region": "Southwest"}})
print(city_data)

###print only the cities name####
print("")
print("cities")
for cities in city_data:
    print(cities)

## print the region of Abuja ###
print('')
print("Abuja region =" ,city_data["Abuja"]["region"])

### claculate and print the total population of all cities ###
total_populaton = sum(city["population"] for city in city_data.values())
print(total_populaton)
   ###PROBLEM 4 ###
print("PROBLEM 4")
   ### Use for loop to print 1 to 10 ###
print("")
for i in range(1,11):
    print(i)

### use for loop to print each character in "PYTHON" ###
print("")
for i in "python" :
    print(i.upper())

### use for loop to calculate the sum of 1 to 100 ####
print("")
n = 100
total = sum(range(1, n+1))
print("Sum of 1 to 100 =", total)
#### while loop ###
### use while loop to print from 10 down  to 1
print("")
x = 10
while x>0:
    print(x)
    x-=1

### use while loop to find the first number greater than 1000 that is divisible by 17
print("")
number = 101
while True:
    if number %17 ==0 :
        print(number)
        break
    number+=1
    
print("PROBLEM 5")
###CONDITIONAL STATMENT ###
###write a function called classify_temprature ###
def classify_temprature(temp):
    if temp>30:
        print(f"Temprature {temp}° : Hot")
    elif temp >20 and temp<31:
        print(f"Temprature {temp}° : Warm")
    elif temp > 10 and temp <20 :
        print(f"Temprature {temp}° : Cool")
    else:
        print(f"Temprature {temp}° : Cold")
#### test for 35° 
print("test for temprature 35°")
classify_temprature(35)
print(" ")

##test for 25°
print("test for temprature 25°")
classify_temprature(25)
print("")

#### test for 15°
print("test for tempratue 15°")
classify_temprature(15)
print("")

### test for 5°
print("test for 5°")
classify_temprature(5)

##problem 6
print("")
print("PROBLEM 6 part A")
print("")
## write a function calculate_distance(x1,y1,x2,y2) that calculate the Euclindean distance between two points
def calculate_distance(x1,y1,x2,y2):
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
    print(f"distance = {distance}")
    
#test with (0,3) and (3,4)
print("test with (0,3) and (3,4)")
x1 = 0
x2 = 3
y1 = 0
y2 = 4
calculate_distance(x1,y1,x2,y2)

print("PROBLEM 6 part B")
#write a function greet_user(name,greet = "Hello")
def greet_user(name,greet = "Hello"):
    return greet+","+ name

print(greet_user('marshall'))
print(greet_user("marshall","welcome"))

##part c
print("PROBLEM 6 part C")
##create a functon analyse_numbers(numbers) that take list of numbers and returns 
#the maximum number
# the minimum number
# the average number
def analyse_numbers(numbers):
    print("maximum number")
    print(max(numbers))
    print("")
    print("minimum number")
    print(min(numbers))
    print("")
    print("average number")
    print(sum(numbers)/len(numbers))

#test with [10,25,30,15,40]
print("\n test with [10,25,30,15,40]")

numbers = [10,25,30,15,40]
analyse_numbers(numbers)

#problem 7
print('\n PROBLEM 7')
#give the string location = "Lagos","Nigeria", "West Africa"
Location =  "Lagos Nigeria West Africa"
print(Location)
#covert to uppercase
print("convert to upper case")
print(Location.upper())


#split into list
print("\n split into lists ")
print(Location.split())
y = Location.split()

# check if the string contain Nigeria
print("\n  check if the string contain Nigeria")
print("Nigeria" in Location)
#relace west Africa with Western Africa
print("\n relace west Africa with Western Africa ")
y[2] = "Western "
print(y)

#count how many times a appears 


print("\n count how many times a appears")
print(Location.count("a"))

print("\n PROBLEM 8")
# write a program that create a file called cities.text
print('\ncreate file name "cities.txt"')
file = os.path.expanduser("~/Downloads/file.txt")
with open(file,"w") as f:
    f.write("lagos,15000000\n")
    f.write("Abuja,3000000\n")
    f.write("Kano,4000000\n")

    ##read the file and print each line
print('read the file and print each line\n')
try:
    with open(file , "r") as f:
        for i in f:
            print(i)
        for i in f:
            city,population = i.strip().split(",")
            population_total +=int(population)
            print(population_total)
except ValueError:
    print("invlid value")
except FileExistsError:
    print("file already exist ")
except FileNotFoundError:
    print("Error file not found")

## problem 9
print("PROBLEM 9")

print('')
# given 
numbers = [1,2,3,4,5,6,7,8,9,10]

# create a list of all squared number
print("\n squared numbers \n")
print([i**2 for i in numbers])
#even numbers only
print("a list of even numbers only")
print("")
even=[i for i in numbers if i%2==0]
print(even)
# a list of numbers greater than 5
print("a list of number greater than 5")
greater=[i for i in numbers if i>5]
print(greater)
print("\n PROBLEM 10")
# Ask user to input 2 numbers
print("calculator")
first_num = int(input("Enter first number :"))
second_num = int(input("Enter second number :"))
try :
    print(f"{first_num}/{second_num} =",first_num/second_num)

except ZeroDivisionError:
    print("Error can not divid by zero")
except ValueError:
    print('input must be a number')
finally:
    print("calculation completed")

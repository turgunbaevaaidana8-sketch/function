def area_circle(radius):
    area = 3.141592 * (radius**2)
    return area

def taxes(money,tax):
    total_due = money + ((money*tax)/100)
    return total_due

def temperature (farenheit):
    celsius = (farenheit - 32) * (5/9)
    return celsius
radius_1 = int(input("Enter a radius value:"))
function1 = area_circle(radius_1)
print("The answer to your query is", round(function1,2))

money1=int(input("Enter money value:"))
tax1=int(input("Enter tax value:"))
print("The answer to your query is", taxes(money1,tax1))

farenheit1 = int(input("Enter farenheit value:"))
print("The answer to your query is",round(temperature(farenheit1),4))
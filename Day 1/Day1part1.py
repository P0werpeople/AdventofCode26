#creates a dictionary and counts how many time that number shows up in the input
#Once counted, sorted numbers then sorts them from low to high
def create_dict():
    numbers = {}
    with open("Day 1/Input_part1.txt", encoding="utf-8") as file:
        for line in file:
            key = line.strip()
            if(key in numbers):
                numbers[key] = numbers[key] + 1
            else:
                numbers[key] = 1
    sorted_numbers = dict(sorted(numbers.items(), key=lambda item: item[1]))     
    return(sorted_numbers)

#Calls create_dict and prints them, this shows the three highest keys
def main():
    sorted_numbers = create_dict()
    print(sorted_numbers)
    print(336*784*560) #Manually multiplied them to get final answer
if __name__ == "__main__":
    main()
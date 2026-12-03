#creates a dictionary and counts how many time that number shows up in the input
#Once counted, sorted numbers then sorts them from high to low
def create_dict():
    numbers = {}
    with open("Day 1/Input.txt", encoding="utf-8") as file:
        for line in file:
            key = line.strip()
            if(key in numbers):
                numbers[key] = numbers[key] + 1
            else:
                numbers[key] = 1
    sorted_numbers = dict(sorted(numbers.items(), key=lambda item: item[1], reverse=True))     
    return(sorted_numbers)

#Calls create_dict and prints them, this shows the three highest keys
def main():
    sorted_numbers = create_dict()
    print(sorted_numbers)
    print(638*643*813) #Manually multiplied them to get final answer
if __name__ == "__main__":
    main()
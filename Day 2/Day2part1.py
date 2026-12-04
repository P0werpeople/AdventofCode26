def calulate_distance():    
    with open("Day 2/Input2.txt", encoding="utf-8") as file:
        waypoints = list(file.readline())

        starting = 'r'
        for waypoint in waypoints:
            print(waypoint)
def main():
    print(calulate_distance())

if __name__ == "__main__":
    main()
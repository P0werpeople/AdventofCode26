def reorganize(): #reorganizing the list to get the max amount of distance
    with open("Day 2/Input2.txt", encoding="utf-8") as file:
        waypoints = list(file.readline())
        colors = ['r', 'v', 'b', 'g', 'y', 'o'] #organized the colors to get the max distance
        waypoint = []
        for color in colors:
            append(waypoint, waypoints.count(color), color)
    return waypoint

def append(waypoint, count, color): #append the amount of waypoint per color
    i = 0
    while (i<count):
        waypoint.append(color)
        i= i + 1
    return waypoint
            

def calulate_distance():
    waypoints = reorganize()
    current = 'r'
    distance = 0
    i = 0
    while (i<len(waypoints)):
        colors = {
            'r' : 0,
            'o' : 1,
            'y' : 2,
            'g' : 3,
            'b' : 4,
            'v' : 5,
        }
        if current == waypoints[i]:
            distance = distance + 6 #Full wrap around
        elif(colors[waypoints[i]] < colors[current]):
            distance = distance + ((6-colors[current]) + colors[waypoints[i]]) #Add it go to the next red then calculate added the next waypoint value
        else:
            distance = distance + abs((colors[current] - colors[waypoints[i]])) #Calculated the distance from the values
        current = waypoints[i] # move to next waypoint
        i= i + 1 
    return distance
def main():
    print(calulate_distance())

if __name__ == "__main__":
    main()
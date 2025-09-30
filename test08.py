import itertools

def success(initial_energy, distance, water_map, combo):
    
    
    
    #print(combo)
    energy=initial_energy
    for i in range(1, distance+1):
        energy=energy-1
        if i == distance:
            return True

        if i in water_map and i in set(combo):
            #print(   "adding "+str(water_map.get(i))+" in station "+ str(i))
            energy=energy+water_map.get(i)
        if energy==0:
            return False


def main():
    num_stations=3
    num_stations_positions=[5,7,10]
    num_water_stations=3
    water_availability=[2,3,5]
    distance=15
    initial_energy=5
    
    
    water_map=dict(zip(num_stations_positions, water_availability))
    #print(water_map)

    
    result=-1
    for number_of_stops in range(0, len(num_stations_positions)+1):
        potential_combos=itertools.combinations(num_stations_positions, number_of_stops)
        for combo in potential_combos:
            if success(initial_energy, distance, water_map, combo):
                result=number_of_stops
                break
        if result>-1:
            break
    
    #for i in range(0, len(num_stations_positions))

   
    #print(str(result))
    print(str(result))


if __name__ == "__main__":
    main()
    
    
    
    
    
    
    

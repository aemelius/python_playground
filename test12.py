def main():
    number_of_tasks=4
    input_q=10

    durations=[3,5,1,1]
    requested= [0,1,2,3]

    x=list(zip(durations, requested))


    uber_dict={}
    for i in range(0, len(x)):
        uber_dict[i]=x[i]




    # ordered dictionary
    incoming = {k: v for k, v in sorted(uber_dict.items(), key=lambda item: (item[1][1], item[1][0]) )}

    # useful dictionary comprehension of sort
    incoming ={k: {'duration' : v[0], 'requested': v[1]} for k,v in incoming.items() }

    schedule=[]


    candidates={}
    ordered_candidates={}
    # let's start the simulation
    time = 0
    next_one=None
    
    
    starting_times={}
    
    while(len(incoming)>0):
        candidates={k:v for k,v in incoming.items() if v['requested']<=time}
        ordered_candidates={k:v for k,v in sorted(candidates.items(), key=lambda item: (item[1]['duration'], item[1]['requested']))}
        print('Ordered candidates: {}'.format(ordered_candidates))
        next_one=list(ordered_candidates.keys())[0] # give the keys even without the .keys() part
        schedule.append(next_one)
        starting_times[next_one]=time
        time=time+candidates[next_one]['duration']
        del incoming[next_one]
        
    waiting_times=[]
    for k in starting_times:
        waiting_times.append(starting_times[k]-requested[k])

    print('Average: {}'.format( format(sum(waiting_times)/len(waiting_times), '.2f'  )  ))
        
    







    print(waiting_times)


if __name__ == "__main__":
    main()

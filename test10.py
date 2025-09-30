import itertools

def done(desired, actual):
    for i in range(0, len(desired)):
        print('I need {}, I got {}'.format(desired[i], actual[i]))
        if desired[i]>actual[i]:
            print('    NOT DONE')
            return False
    print('    DONE')
    return True
    
def all_completed(set1, set2):
    return set1==set2

def get_number_of_iterations(available_resources, requirements, state, employees):
    print('Evaluating order: {}'.format(employees))
    number_of_employees=len(employees)
    counter=0
    
    completed=set()
    
    while(True):
        freed_resources=False
        print('counter pre:{}'.format(counter))
        counter=counter+1
        print('counter after:{}'.format(counter))
        print('Iteration {}'.format(counter))
        print('    Pool: {}'.format(available_resources))
        for id in employees:
            print('Employee {} - Required {}; actual {}'.format(id,requirements[id], state[id] ))
            if id not in completed:
                for i in range(0, len(available_resources)):
                    available=available_resources[i]
                    required=requirements[id][i]
                    already_present=state[id][i]
                
                    required_delta = required-already_present
                    if required_delta>0:

                
                        actual_delta=min(available, required_delta)
                        print('Pool- {} units for resource {}'.format(actual_delta, i))
                
                        available_resources[i]=available - actual_delta
                        state[id][i]=state[id][i]+actual_delta
        for id in employees:
                if done(requirements[id], state[id]):
                    print('COMPLETED {}'.format(id))
                    # return stuff
                    for k in range(0, len(state[id])):
                        print('Pool+ {} units for resource {}'.format(state[id][k], k))
                        
                        available_resources[k]=available_resources[k]+state[id][k]
                        print('    Pool: {}'.format(available_resources))
                        state[id][k]=0
                
                    # mark as completed
                    completed.add(id)
                    print('RETURNED RESOURCES FOR {}'.format(id))
                    freed_resources=True
                    print('Completed id {}'.format(id))
                else:
                    print('NOT COMPLETED id {}'.format(id))        
        if all_completed(set(employees), completed):
            #print('Returning {}'.format(counter))
            print('After iteration {} I have completed: {}'.format(counter, list(completed)))
            
            return counter
        else:
            print('After iteration {} I have completed: {}'.format(counter, list(completed)))
            # exit condition
            # no one completed anything this round, it means there were no returns, so the loop would go on forever
            if not freed_resources:
                return -1
    
    
def string_to_int_2d(matrix):
    for i in range(0, len(matrix)):
        for k in range (0, len(matrix[i])):
            matrix[i][k]=int(matrix[i][k])
    return matrix

def main():
    result=None
    

    number_of_employees=3

    requirements="""2 4 0
0 0 1
0 1 6"""


    initial_state="""3 5 10
1 3 4
2 3 5"""
    available_resources=[2,2,0]
    requirements=[ x.split(' ') for x in  requirements.split('\n')]
    initial_state=[ x.split(' ') for x in initial_state.split('\n')]
    

    requirements=string_to_int_2d(requirements)
    initial_state=string_to_int_2d(initial_state)
    
    
    order= [None] * number_of_employees
    for i in range(0, len(order)):
        order[i]=i
        
    options=list(itertools.permutations(order))
    
    # efficiency metric: number of iterations
    
    results={}
    for option in options:
        results[option]=get_number_of_iterations(available_resources, requirements, initial_state, option)
   

    print(results)
    #print(get_number_of_iterations(available_resources, requirements, initial_state, (2,1,0)))
 


if __name__ == "__main__":
    main()

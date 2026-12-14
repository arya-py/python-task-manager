tasks=[]

def view_tasks(acts):
    if not acts:
        print('NO TASKS')
        return
    for index,act in enumerate(acts,start=1):
        print(f"{index}. {act}")


options = """===== TASK MANAGER =====
1.Add Task
2.View Task
3.Delete Task
4.Exit"""


while True:
    print(options,end='\n\n')
    picked_task=input('Choose an option: ').strip().title()

    if picked_task=='Add Task':
        while True:
            task=(input('Enter task (enter done to exit):').strip())

            if task.lower() == 'done':
                break 
            elif not task:
                print('Task cannot be empty')
                continue
            tasks.append(task)
        print('Tasks added sucessfully.') 
        input('Press ENTER to return to menu.\n') 
        

    elif picked_task=='View Task':
        view_tasks(tasks)
        input('Press ENTER to return to menu.\n')

    elif picked_task=='Delete Task':
        return_to_menu = False
        if not tasks:
            print('No available tasks to delete.')
        else:
            view_tasks(tasks)
            print() 
            dlt_task = None          
            while True:
                try:
                    if dlt_task is None:
                        dlt_task = int(input('Enter task no. to delete: \n'))
                        print()
                   
                    if 1 <= dlt_task <= len(tasks):
                        while True:
                            final_choice = input(f'Are you sure you want to delete task{dlt_task} (Yes/No): \n').title()
                            print()
                            if final_choice== 'Yes':
                                deleted_task = tasks.pop(dlt_task-1)
                                print (f'{deleted_task} deleted sucessfully!\n')
                                break
                            elif final_choice == 'No':
                                print('Deletion Cancelled.')
                                choice = input('Enter task number or press ENTER to go to menu:').strip()
                                if not choice:
                                    return_to_menu = True
                                    break
                                else:   
                                    dlt_task = int(choice)
                                    break
                            else:
                                print('Enter Yes or No.')
                                continue 
                        if return_to_menu:
                            break 
                        if final_choice == 'Yes':
                            break
                    else:
                        print('Invalid number.Enter a valid number.\n')
                        dlt_task = None
                except ValueError:
                    print('Invalid input.Enter a valid number.\n')
                    dlt_task = None

        input('Press ENTER to return to menu.\n')
                
    elif picked_task=='Exit':
        print('Exiting...')
        break
    else:
        print('invalid option')
    
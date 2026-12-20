from connection import create_table,create_task,show_task,delete_task,update_task,add_task
while True:
    create_table()
    print("1.Create task")
    print("2.Viw task")
    print("3.DELETE TASK")
    print("4.Update Task")
    print("5.Add task")
    print("0.Exit")
    choice=int(input("Выберите Действие: "))
    
    match choice:
        case 1:
            print ("Create task !")
            title=input("Enter your title: ")
            about=input("About: ")
            status=create_task(title,about)
        case 2: 
            print("Youre TASKS")
            tasks=show_task()
            if tasks:
                for task in tasks:
                    print (f"""
                           Task id: {task[0]}
                           Task title: {task[1]}
                           Task about: {task[2]}    
                           Task created at: {task[3]}
                           Task status: {task[4]}    """)
        case 3:
            tasks=delete_task()
            if tasks:
                for task in tasks:
                    print(f"""
                    Task id {task[0]}
                    Task title {task[1]}   
                        """)
        case 4:
            tasks=update_task()
            if tasks:
                for task in tasks:
                    print(f"""
                          Task id: {task[0]}
                          Task title: {task[1]}
                          Task about: {task[2]}    
                          Task created at: {task[3]}
                          Task status: {task[4]}  
                          """)
        case 5:
            title=input("Enter title")         
            new_task=add_task(title)
       
        case 0: 
            print("Exit")
            break
            
    
    




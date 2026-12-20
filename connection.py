import psycopg2
from dotenv import load_dotenv
import os


load_dotenv()



def connection():
  try:
        conn=psycopg2.connect(
            dbname="works_db",
            host="localhost",
            password=os.getenv("DB_PASSWORD"),
            user="postgres",
            port="5432"
            
    )
        return conn
  except Exception as error:
      print(f"Error in connection: {error}")
      
def create_table():
   try:
       conn=connection()
       cur=conn.cursor()
       cur.execute(
           """CREATE TABLE IF NOT EXISTS Task(
               ID serial PRIMARY KEY,
               title varchar(100),
               about text,
               created_at timestamp default now(),
               status boolean default false
           );
           """)
   except Exception as error:
       print(f"Error in create_table {error}")
    
   finally:
       conn.commit()
       cur.close()
       conn.close()
       
def create_task(title,about):
    try:
        conn=connection()
        cur=conn.cursor()
        cur.execute("""
        INSERT INTO Task(title,about) VALUES
        (%s,%s)
        """, (title,about))
        return True
    except Exception as error:
        print(f"Error in create_task {error}")
        return False
    finally:
        conn.commit()
        cur.close()
        conn.close() 
def show_task():
    try:
        conn=connection()
        cur=conn.cursor()
        cur.execute("""
        SELECT * FROM Task
        WHERE ID in (5,6)
                    """)
        tasks=cur.fetchall()
        return tasks
    except Exception as error:
        print(f"Error in show_task {error}")
        
    finally:
        conn.commit()
        cur.close()
        conn.close()
def delete_task():
    try:
        conn=connection()
        cur=conn.cursor()
        cur.execute("""
        DELETE FROM Task 
        WHERE ID IN(3,4)           
                     """)
        print(f"Deletted {cur.rowcount}")
    except Exception as error:
        print(f"Error in delete_task {error}")
    finally:
        conn.commit()
        cur.close()
        conn.close()
        
def update_task():
    try:
        conn=connection()
        cur=conn.cursor()
        cur.execute("""
        UPDATE Task
        SET Title = 'ML ENGENEER SENIOR'
        WHERE id = 5""")
        print("Успешно изменен")
        
    except Exception as error:
        print(f"Error in update_task {error}")
        
    finally:
        conn.commit()
        cur.close()
        conn.close()
        

def add_task(title):
    try:
        conn=connection()
        cur=conn.cursor()
        cur.execute("""
           INSERT INTO Task(title) VALUES
           (%s)""",(title,))
        new_task=cur.fetchone()
        conn.commit()
        return new_task[0]
        
    except Exception as error:
        print(f"Error in add_task {error}")

    finally:
        conn.commit()
        cur.close()
        conn.close()
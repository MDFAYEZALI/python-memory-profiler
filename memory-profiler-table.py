from prettytable import PrettyTable
from memory_profiler import profile

def maketable():
    myTable = PrettyTable(["Student Name", "Class", "Section", "Percentage"]) 
  
# Add rows 
    myTable.add_row(["Student A", "X", "B", "91.2 %"]) 
    myTable.add_row(["Student B", "X", "C", "63.5 %"]) 
    myTable.add_row(["Student C", "X", "A", "90.23 %"]) 
     

    print(myTable)

 
@profile
def my_func():
    maketable()

if __name__ == '__main__':
    my_func()
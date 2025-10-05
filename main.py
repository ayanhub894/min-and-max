import array as arr
def minimum(a, size): 
   temp = a[0] 
   for i in range(0, size):  
        temp = min(a[i], temp)   

   return temp

        

def maximum(a, size): 
    for i in range(0, size): 
        temp = a[0]  
        for i in range(0, size):  
            temp = max(a[i], temp) 

    return temp
        
number_of_elements = int(input("Enter number of elements: "))    
elements = [] 
for i in range(number_of_elements): 
    element = int(input("Enter element: "))    
    elements.append(element) 
array_elements = arr.array('i', elements)
print("Minimum element is:", minimum(array_elements, number_of_elements)) 
print("Maximum element is:", maximum(array_elements, number_of_elements
                                 )) 

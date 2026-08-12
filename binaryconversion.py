#write a program to convert a decimal number to binary
def decimal_to_binary(decimal_number):
    if decimal_number < 0:
        raise ValueError("Input must be a non-negative integer.")
    
    binary_number = ""
    
    if decimal_number == 0:
        return "0"
    
    while decimal_number > 0:
        remainder = decimal_number % 2
        binary_number = str(remainder) + binary_number
        decimal_number = decimal_number // 2
    
    return binary_number
print(decimal_to_binary(10))  
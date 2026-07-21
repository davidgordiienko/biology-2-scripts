input_str = input("Enter DNA sequence: ")
output_str = ""

for char in input_str:
    if char.upper() == "T":
        output_str += "U"
    else:
        output_str += char.upper()

print(output_str)
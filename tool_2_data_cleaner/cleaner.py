import csv
import sys
import json

products = []
blank_rows = 0
duplicate_rows = 0
invalid_price = 0
total_rows = 0
valid_rows = 0

with open("config.json" , "r") as file:
    config = json.load(file)
    safe_ranges = config["SAFE_RANGES"]
    
flagged_rows = []
filename = sys.argv[1] if len(sys.argv) > 1 else "sample_messy.csv"      
try:
    with open(filename) as file:
        reader = csv.DictReader(file)
        for row in reader:
            total_rows += 1
            is_blank = True                            # for removing blank rows line 10-18
            for value in row.values():
                if value and value.strip() != "":
                    is_blank = False
                    break
            
            if is_blank:
                blank_rows += 1
                continue
            
            row["Item_ID"] = row["Item_ID"].strip()
            row["Product_Name"] = " ".join(row["Product_Name"].split()).title()
            row["Category"] = " ".join(row["Category"].split()).title()
            row["Price_USD"] = row["Price_USD"].strip()
                    
            if  row  in products :
                duplicate_rows += 1
                continue
                    
            
            try:                                         # for detect invalid price
                price = float(row["Price_USD"])

            except ValueError:
                invalid_price += 1
                continue 
            
            min_price, max_price = safe_ranges["Price_USD"]
            if price < min_price or price > max_price:
                flagged_rows.append(f"Item {row['Item_ID']}: Price {price} is out of range")
            
            products.append(row)
            valid_rows += 1  
except FileNotFoundError:
    print(f"Error: '{filename}' not found.")
    sys.exit(1)
print("The number of Total Rows : ",total_rows)
print("The number of Blank Rows : ",blank_rows)
print("The number of Duplicate Rows : ",duplicate_rows)
print("The number of Invalid Price : ",invalid_price)
print("The number of Valid Rows : ",valid_rows)
    
for flagged_value in flagged_rows:
    print(flagged_value)

        
for product in products:
    a = product['Item_ID']
    b = product['Product_Name']
    c = product['Category']
    d = product['Price_USD']
    print(f"{a} | {b : <20} | {c : <16} | {d : >8}")
    # print(product)
    
    
with open("cleaned.csv" , "w" , newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["Item_ID" , "Product_Name" , "Category" , "Price_USD"])
    writer.writeheader()
    for row in products:
        writer.writerow(row)
        
with open("report.txt" , "w") as file:
    file.write(
        
        f"The number of Total Rows :{total_rows}\n"
        f"The number of Blank Rows :{blank_rows}\n"
        f"The number of Duplicate Rows :{duplicate_rows}\n"
        f"The number of Invalid Price :{invalid_price}\n"
        f"The number of Valid Rows :{valid_rows}\n"
    )
    for flagged_value in flagged_rows:
        file.write( 
                   f"{flagged_value}\n" 
        )

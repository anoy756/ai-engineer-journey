import csv

products = []
blank_rows = 0
with open("sample_messy.csv") as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        
        is_blank = True                            # for removing blank rows line 10-18
        for value in row.values():
            if value and value.strip() != "":
                is_blank = False
                break
        
        if is_blank:
            blank_rows += 1
            continue
        
            
        
        products.append(row)
for product in products:
    print(f"{product['Item_ID']} | {product['Product_Name'].strip().title() : <20} | {product['Category'].strip().title() : <16} | {product['Price_USD'] : >8}")
    # print(Product)
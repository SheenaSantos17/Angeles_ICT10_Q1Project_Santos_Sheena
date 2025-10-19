from pyscript import display 

#This is just a commment --> String Data Type
restaurant_name=" ♡ Love Latte ♡" 
owner = "Sheena Santos"

#Int Data Type
year_since="2025"

#Float Data Type 
tax_rate= 0.08

#Floar Datat Type 
delivery= True 
dine_in= True
TakeOut= False 

#List Data Type 
product_names=["Latte Macchiato", "Mocha", "Iced Latte", "Cappucino", "Espresso","Frappucino", "Irish","Flat White","Americano","Glace","Caramel Frappe", "Breve","Choco Cheese","Banana Choco","Lyche Yakult","Taro Latte","Red Velvet","Chocolate Drink", "Mango Yakult", "Matcha Latte"]

#Tuple Data Type
business_hours= ("11:00AM", "10:00PM")

#Dictionary Data Type 
menu={
    "Latte Macchiato":100, 
    "Mocha":70, 
    "Iced Latte":115,
    "Cappucino":90, 
    "Espresso":90, 
    "Frappucino":60, 
}

#Se Data Type
commont_allergens={"gluten", "dairy","nuts"}

#Connecting variable to the actual code
display(restaurant_name, target="name1")
display(f"Owner:{owner}", target="owner")
display(f"Since{year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

display (product_names[0], target="prod1")
display(f"P{menu [product_names[0]]:.2f}",target= "price1")

display (product_names[1], target="prod2")
display(f"P{menu [product_names[1]]:.2f}",target= "price2")

display (product_names[2], target="prod3")
display(f"P{menu [product_names[2]]:.2f}",target= "price3")

display (product_names[3], target="prod4")
display(f"P{menu [product_names[3]]:.2f}",target= "price4")

display (product_names[4], target="prod5")
display(f"P{menu [product_names[4]]:.2f}",target= "price5")


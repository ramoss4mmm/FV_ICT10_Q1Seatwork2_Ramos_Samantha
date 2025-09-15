from pyscript import document, display

#this is a string
restaurant_name = "The Coffee House"
owner_name = "Samantha Ramos"
menu1 = "MENU"

product_name1 = "Matcha Latte"
product_name2 = "Latte"
product_name3 = "Americano"
product_name4 = "Espresso"
product_name5 = "Frappe"
product_name6 = "Cookie"

menu_price1 = "₱ 200"
menu_price2 = "₱ 170"
menu_price3 = "₱ 160"
menu_price4 = "₱ 120"
menu_price5 = "₱ 160"
menu_price6 = "₱ 120"

#this is an integer
year_established = 2025

#this is a floating-point
tax_rate = 0.12

#this is a list
business_hours = {"9:00am -", " 9:00pm"}
common_allergens = {"Milk", "Soy", "Nuts"}

#this is a boolean
has_delivered = True

#display

#div1
document.getElementById("restoName").textContent = restaurant_name
document.getElementById("ownerName").textContent = owner_name
document.getElementById("yearFounded").textContent = year_established

#div2

#heading
document.getElementById("menu").textContent = menu1

#menu items
document.getElementById("item1").textContent = product_name1
document.getElementById("item2").textContent = product_name2
document.getElementById("item3").textContent = product_name3
document.getElementById("item4").textContent = product_name4
document.getElementById("item5").textContent = product_name5
document.getElementById("item6").textContent = product_name6

#menu prices
document.getElementById("price1").textContent = menu_price1
document.getElementById("price2").textContent = menu_price2
document.getElementById("price3").textContent = menu_price3
document.getElementById("price4").textContent = menu_price4
document.getElementById("price5").textContent = menu_price5
document.getElementById("price6").textContent = menu_price6

#div3
display(f"Open Hours: {''.join(business_hours)}", target= "openhours")
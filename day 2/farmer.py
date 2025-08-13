'''
Farmer Problem Statement
Mahesh is a farmer and owns 80 acres of land. His land is equally divided into 5 segments. He grows
tomatoes in the 1st segment, potatoes in the 2nd segment, cabbage in the 3rd segment, sunflower in
the 4th segment and sugarcane in the 5th segment.
He is converting his land from chemical-driven farming to chemical-free farming. Mahesh starts with
the conversion of vegetables into chemical-free produce. He spends the first 6 months doing the same.
He then converts the sunflower land bank into chemical-free farming. This takes him another 4
months. Finally, he converts sugarcane into chemical-free farming over the next 4 months.
He gets a yield of the following for tomatoes. 30% of his tomato land gives him 10 tonne yield per acre.
The remaining 70% of his tomato land gives him 12 tonnes yield per acre. The selling price of tomato
is Rs. 7 per Kg.
The yield of potatoes is 10 tonnes per acre. He sells each kg at Rs. 20.
The yield of cabbage is 14 tonnes per acre. He sells each kg at Rs. 24.
The yield of sunflowers is 0.7 tonnes per acre. He sells each kg at Rs. 200.
The yield of sugarcane is 45 tonnes per acre. He sells each tonne at Rs. 4,000.
All the crops are sowed at the same time. Mahesh gets the above yield at the above-mentioned rate
in one crop cycle across his entire land of 80 acres.
What is
a. The overall sales achieved by Mahesh from the 80 acres of land.
b. Sales realisation from chemical-free farming at the end of 11 months?
'''
# Total land
total_acres = 80
acres_per_crop = total_acres / 5  # 16 acres each

# Tomato
# 30% at 10 t/acre, 70% at 12 t/acre
tomato_yield = (0.3 * acres_per_crop * 10 + 0.7 * acres_per_crop * 12) * 1000  # in kg
tomato_price = 7
tomato_sales = tomato_yield * tomato_price

# Potato
potato_yield = acres_per_crop * 10 * 1000  # in kg
potato_price = 20
potato_sales = potato_yield * potato_price

# Cabbage
cabbage_yield = acres_per_crop * 14 * 1000  # in kg
cabbage_price = 24
cabbage_sales = cabbage_yield * cabbage_price

# Sunflower
sunflower_yield = acres_per_crop * 0.7 * 1000  # in kg
sunflower_price = 200
sunflower_sales = sunflower_yield * sunflower_price

# Sugarcane
sugarcane_yield = acres_per_crop * 45  # in tonnes
sugarcane_price = 4000
sugarcane_sales = sugarcane_yield * sugarcane_price

# Total sales
total_sales = tomato_sales + potato_sales + cabbage_sales + sunflower_sales + sugarcane_sales

# Chemical-free sales after 11 months (everything except sugarcane)
chemical_free_sales = tomato_sales + potato_sales + cabbage_sales + sunflower_sales

print("a. Total sales from 80 acres of land: Rs.", total_sales)
print("b. Sales from chemical-free farming after 11 months: Rs.", chemical_free_sales)

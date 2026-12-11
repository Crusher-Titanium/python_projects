# prices are in hryvnias/UAH
latte = 70
sandwich = 55
customer_name = "Andrey"
discount = 20 # %
receipt_sum = latte + sandwich
total = (receipt_sum / 100) * (100 - discount) # subtart 20% off sum
# printing receipt
print("=======================")
print("========receipt========")
print("=======================")
print("========customer=======")
print(f"========{customer_name}=========")
print("=======================")
print(f"==latte======={latte}=======")
print(f"==sandwich===={sandwich}=======")
print(f"==sum========={receipt_sum}======")
print(f"==discount===={discount}%======")
print(f"==total======={total}====")
print("=======================")

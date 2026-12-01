def calculate_change(paid, price):
    change = paid - price
    return change 
snack_price = 25
print('Snak vending machine :) ')
print('The price for this snack is', snack_price, 'credits')
total_inserted = 0
coins_inserted = 0
while True:
    amount_paid = int(input('Enter your credits: 1, 5, 10, 25'))
    if amount_paid != 1 and amount_paid != 5 and amount_paid != 10 and amount_paid != 25:
        print('Invalid coin')
        continue
    total_inserted += amount_paid
    coins_inserted += 1
    print(f'Inserted {amount_paid}. Total that you have paid is {total_inserted}')
    if total_inserted >= snack_price:
        print('Engough money now has been inserted!')
        break
change_due = calculate_change(total_inserted, snack_price)

print('Dispensing snack to customer.....')

if change_due == 0:
    pass
else:
    print(f'Here is your change: {change_due} units')

print('\nYOUR PURCHASE SO FAR!!!') 
print('Snack price:', snack_price)
print('Coins inserted:', coins_inserted) 
print('Total paid:', total_inserted)
print('Change given:', change_due)
print('Thanks for buying from the snak machine!')

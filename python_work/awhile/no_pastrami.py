import time
# make a list of sandwich orders
sandwich_orders = [
    'tempeh LT',
    'pastrami',
    'Falafel',
    'pastrami',
    'chickpea salad',
    'bahn mi',
    'pastrami',
    'reuben',
    'grilled cheese'
]
# make an empty list of finished sandwiches
finished_sandwiches = []

print("\nWe have no Pastrami and are canceling all orders for Pastrami.")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

while sandwich_orders:
    current_sandwich = sandwich_orders.pop()
    print(f"\nWorking on sandwich {current_sandwich.title()}")
    time.sleep(3)
    finished_sandwiches.append(current_sandwich)
    print(f"I made your {current_sandwich.title()} sandwich.")

# print all of the sandwiches made
print("\n---- Today's Sandwiches ----")
for sandwich in finished_sandwiches:
    print(f"{sandwich.title()} sandwich")
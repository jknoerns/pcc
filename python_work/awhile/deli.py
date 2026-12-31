import time
# make a list of sandwich orders
sandwich_orders = ['tempeh LT', 'Falafel', 'chickpea salad', 'bahn mi', 'reuben', 'grilled cheese']
# make an empty list of finished sandwiches
finished_sandwiches = []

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
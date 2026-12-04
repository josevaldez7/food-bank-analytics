import csv
from datetime import date, timedelta
import random

random.seed(42) # seed to keep data the same

product_ids = list(range(1, 16)) # create a list of product ids (1-15)
agency_ids = list(range(1, 9)) # create a list of agency ids (1-8)

start_date = date(2026, 1, 1)
end_date = date(2026, 6, 30)
days_between = (end_date - start_date).days
distribution_dates = [] # list to hold random distribution dates

# add random distribution dates to our list
for i in range (150):
    random_days = random.randrange(days_between + 1)
    random_date = start_date + timedelta(days=random_days)
    distribution_dates.append(random_date)
distribution_dates.sort()

# list to keep track of all the donations we received (info from our donations csv file)
donations = []

# initialize inventory dictionary for all 15 products our simluation will be handling and set their initial stock to 0
inventory = {i : 0 for i in range (1, 16)}

# read in all our donations data
with open('donations.csv', 'r', newline='') as file:
    reader = csv.reader(file)
    header = next(reader)
    for row in reader:
        donations.append(row)

# sort the donations by date using a lambda function
# lambda: a small, anonymous function (a shortcut for defining a simple function without using def)
# lambda syntax: lambda parameter : expression
sorted_donations = sorted(donations, key=lambda row: row[2])

donation_index = 0 # pointer to keep track of the index of the next unprocessed donation
distribution_id = 1 # value to keep track of what distribution we are processing

with open('distributions.csv', 'w', newline='') as file: 
    writer = csv.writer(file)

    # write the headings to the distributions csv file
    writer.writerow(["distribution_id", "product_id", "agency_id",
                        "distribution_date", "quantity_lbs"])

    for distribution_date in distribution_dates: # iterate through sorted distribution dates
        while donation_index < len(sorted_donations) and date.fromisoformat(sorted_donations[donation_index][2]) <= distribution_date: # process unprocessed donations tha arrived on or before the current distribution date

            product_id = int(sorted_donations[donation_index][1]) # gather the id of the product associated with the current donation
            quantity = int(sorted_donations[donation_index][4]) # gather the quantity we received for that product

            inventory[product_id] += quantity # update the quantity for that product in our inventory dictionary

            donation_index += 1 # move on to the next donation

        # after you have processed all the donations up the the current distribution date, identify all products that have avaialble inventory
        available_products = [product_id for product_id, quantity in inventory.items() if quantity > 0]

        if not available_products: # if no products are available, skip this distribution date
            continue
        else: 
            random_product = random.choice(available_products) # select an available product at random
            product_inventory = inventory[random_product]   # gather that products inventory
            max_quantity = min(200, product_inventory)  # find the max quantity we can distribute
            min_quantity = min(50, max_quantity)    # find the min quantity we can distribute
            distribution_quantity = random.randint(min_quantity, max_quantity) # find a value between the min and max to distribute
            agency = random.choice(agency_ids) # select a random agency to give this product to

            inventory[random_product] -= distribution_quantity  # remove that quantity we distributed from our inventory
        print("Distribution date:", distribution_date)
        print("Selected product:", random_product)
        print("Inventory before:", product_inventory)
        print("Distributed quantity:", distribution_quantity)
        print("Inventory after:", inventory[random_product])
        print()

        # create the row containing the information of the product we distributed, what agency received the product, when they received it, and how much they received
        distribution_row = [distribution_id, 
                            random_product, 
                            agency, 
                            distribution_date, 
                            distribution_quantity]
        
        # write this information to the csv file
        writer.writerow(distribution_row)

        # increase the distribution_id primary key so each distribution record is unique
        distribution_id += 1

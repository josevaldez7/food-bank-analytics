import random

# date represents a calnder date consisting of a year, month, and day (specific pointin time)
# timedelta represents a duration of time, such as 10 days or 30 days (duration)
from datetime import date, timedelta
import csv

# Create a list of all the possible food donors
donors = ["Local Farm A", "Grocery Partner A", "Community Food Drive", "Grocery Partner B", "Local Farm B"]

# Create a range of product ids from 1-15, since there are 15 total products
product_ids = list(range(1, 16))

# Generate a random seed to we always produce the same donations
random.seed(42)

# Set the possible start and end dates
start_date = date(2026, 1, 1)
end_date = date(2026, 6, 30)

# calculate the number of days between the dates (.days converts it to integer instead of leaving it as a timedelta object)
days_between = (end_date - start_date).days

# Open the output file, write to it, and prevent adding newlines after each row is added
with open("donations.csv", "w", newline="") as file:
        writer = csv.writer(file)

        # Add the headings for the csv file for the different columns
        writer.writerow(["donation_id","product_id","donation_date","donor_name","quantity_lbs"])

        for donation_id in range(1, 201):

                # generate a random number of days (need the + 1 to include upper bound and ensure June 30 is added) 
                random_days = random.randrange(days_between + 1)

                # adds the randomnly generated number of days to the start date (ex: 45 days -> 2026-01-01 -> 2025-02-15)
                random_date = start_date + timedelta(days=random_days)

                # create each entrys row with all its associated data
                row = [donation_id, 
                       random.choice(product_ids), 
                       random_date, 
                       random.choice(donors), 
                       random.randint(50, 500)]

                #write the row to the csv file
                writer.writerow(row)

# Session 2: Dataset Creation & Data Cleaning

## Objective: Create a realistic fictional food bank dataset, identify and resolve data quality issues using Excel, and prepare the data for importing into MySQL during Session 3. 

---

Before we create any data, we must think about how a food bank operates:
1. A donor donates a quantity of food. 
2. The food bank receives and stores that food. 
3. A partner agency receives food from the food bank. 
4. The food bank tracks how much food remains available. 


Therefore, we will have 4 separate tables to represent the data:
1. Products - will have product id, product name, category, and minimum stock lbs. 
2. Donations - will have donation id, product id, donation date, donor name, and quantity lbs.
3. Agencies - will have agency id, agency name, and city
4. Distributions - will have distribution id, product id, agency id, distribution date, and quantity lbs. 

The tables will look something like this: 
![alt text](tables.png)

## Populating the Donations data (generate_donations.py):
- In order to quickly populate the donations data, I will be creating a python file that randomly generates hundreds of fake data entries. In this python script I will be using the random, datetime, and csv modules. I will use random to randomly chose entries for the data, datetime to generate random dates for each entry, and csv to write all of this data out to a cvs file that we can then import to excel and use as our data. 


## Creating and Processing the Distributions Data (generate_distributions_data.py)
- This python script reads in all of our donations data from our csv file and sorts them by date to create a realisitc timeline of all the donations received. It also creates a list of random distribution dates that we will use to simulate distributing the food we are receiving, also sorting them by date. We then process these distribution dates, but before each one we process all the donations we have received up until that distribution date, updating our inventory with all the product that will be avaiable at each distribution. We then select an avaliable product at random, find a valid quantity that we can distribute from this product, and select a random agency and amount to receive this product. We update our inventory records to ensure all of our product's inventory is properly maintaned and we write this information to our distributions csv file. Essentially we are simulating a realistic timeline where we can receive donations and distributions at random dates, verifying that we have enough product to distribute before doing so. 

- distribution_dates: list of sorted dates where food will be distributed
- sorted_donations: list of lists containing all the donations we have received sorted by the date we received them
- inventory: a dictionary that holds the product ids as the key and quanity of food for each product that we have in a particular point in our simulation
- donation index: pointer used to check if we still have donations to process

Updating donations/distributions:
1. For every date we have that we need to send a food distribution
2. Loop through all the donations we have received so far but only up to the given distribution date
3. Gather the product id and quantity of food received for that product and update it in our inventory dictionary
4. Make a list of all the avaliable products we have received so far after the current donations

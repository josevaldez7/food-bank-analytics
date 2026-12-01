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

## Populating the Donations data:
- In order to quickly populate the donations data, I will be creating a python file that randomly generates hundreds of fake data entries. In this python script I will be using the random, datetime, and csv modules. I will use random to randomly chose entries for the data, datetime to generate random dates for each entry, and csv to write all of this data out to a cvs file that we can then import to excel and use as our data. 
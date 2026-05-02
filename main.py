import os



import os
import csv
import random
from datetime import datetime, timedelta

# ফাইলগুলোর পাথ ডিফাইন করা
DATA_DIR = "data_files"
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.csv")
USERS_FILE = os.path.join(DATA_DIR, "users.csv")
RENTALS_FILE = os.path.join(DATA_DIR, "rentals.csv")

CATEGORIES = ["ELECTRONICS", "FURNITURE", "VEHICLES", "TOOLS", "OUTDOOR", "SPORTS", "MUSIC"]

def initialize_data():
    # ১. প্রথমে চেক করব data_files ফোল্ডারটা আছে কিনা
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created directory: {DATA_DIR}")

    # ২. ইউজার ডেটা চেক ও জেনারেশন (ধরা যাক ৫০,০০০ জন ইউজার)
    if not os.path.exists(USERS_FILE):
        print("Generating users.csv...")
        with open(USERS_FILE, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["id", "name", "email", "securityScore"]) # Header
            
            for i in range(1, 50001):
                writer.writerow([
                    i, 
                    f"User_{i}", 
                    f"user{i}@rentpi.com", 
                    random.randint(10, 100)
                ])
        print("Users generated successfully!")

    # ৩. প্রোডাক্ট ডেটা চেক ও জেনারেশন (৫ লাখ প্রোডাক্ট)
    if not os.path.exists(PRODUCTS_FILE):
        print("Generating products.csv...")
        with open(PRODUCTS_FILE, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["id", "name", "category", "pricePerDay", "ownerId"]) # Header
            
            for i in range(1, 500001):
                writer.writerow([
                    i,
                    f"Premium Item #{i}",
                    random.choice(CATEGORIES),
                    round(random.uniform(10.0, 500.0), 2),
                    random.randint(1, 50000)
                ])
        print("Products generated successfully!")

    # ৪. রেন্টাল ডেটা চেক ও জেনারেশন (১০ মিলিয়ন রেন্টাল)
    if not os.path.exists(RENTALS_FILE):
        print("Generating rentals.csv (10 Million rows)... This might take a minute.")
        start_base = datetime(2025, 1, 1)
        
        with open(RENTALS_FILE, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["id", "productId", "ownerId", "renterId", "rentalStart", "rentalEnd", "discountPercent"])
            
            # ১০ মিলিয়ন লুপ চালালে ফাইলের সাইজ প্রায় ৫০০-৬০০ MB হবে ডিস্কে
            for i in range(1, 10000001):
                s_date = start_base + timedelta(days=random.randint(0, 365))
                e_date = s_date + timedelta(days=random.randint(1, 14))
                writer.writerow([
                    i,
                    random.randint(1, 500000),
                    random.randint(1, 50000),
                    random.randint(1, 50000),
                    s_date.strftime('%Y-%m-%dT%H:%M:%SZ'),
                    e_date.strftime('%Y-%m-%dT%H:%M:%SZ'),
                    random.choice([0, 5, 10, 15, 20])
                ])
                # প্রতি ১ মিলিয়ন পর পর একটা প্রিন্ট দিলে বুঝতে সুবিধা হবে কতটুকু হলো
                if i % 1000000 == 0:
                    print(f"Generated {i // 1000000}M rentals...")
        print("Rentals generated successfully!")

if __name__ == "__main__":
    initialize_data()
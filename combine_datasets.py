import pandas as pd
import json
import re
import os

# Get the directory path
base_path = r"c:\Users\dhanu\Desktop\Hackathon"

# Step 1: Load CSV Data (Orders)
print("Step 1: Loading orders.csv...")
orders_df = pd.read_csv(os.path.join(base_path, "orders.csv"))
print(f"Loaded {len(orders_df)} orders")
print(f"Orders columns: {orders_df.columns.tolist()}")
print()

# Step 2: Load JSON Data (Users)
print("Step 2: Loading users.json...")
with open(os.path.join(base_path, "users.json"), 'r') as f:
    users_data = json.load(f)
users_df = pd.DataFrame(users_data)
print(f"Loaded {len(users_df)} users")
print(f"Users columns: {users_df.columns.tolist()}")
print()

# Step 3: Load SQL Data (Restaurants)
print("Step 3: Loading restaurants.sql...")
with open(os.path.join(base_path, "restaurants.sql"), 'r') as f:
    sql_content = f.read()

# Parse SQL INSERT statements
restaurants_data = []
insert_pattern = r"INSERT INTO restaurants VALUES \((\d+),\s*'([^']*)',\s*'([^']*)',\s*([\d.]+)\)"
matches = re.findall(insert_pattern, sql_content)
for match in matches:
    restaurants_data.append({
        'restaurant_id': int(match[0]),
        'restaurant_name_master': match[1],
        'cuisine': match[2],
        'rating': float(match[3])
    })
restaurants_df = pd.DataFrame(restaurants_data)
print(f"Loaded {len(restaurants_df)} restaurants")
print(f"Restaurants columns: {restaurants_df.columns.tolist()}")
print()

# Step 4: Merge the Data using Left Joins
print("Step 4: Merging datasets...")
print("Joining orders with users (left join on user_id)...")
merged_df = orders_df.merge(users_df, on='user_id', how='left')
print(f"After joining users: {len(merged_df)} rows")

print("Joining with restaurants (left join on restaurant_id)...")
merged_df = merged_df.merge(restaurants_df, on='restaurant_id', how='left')
print(f"After joining restaurants: {len(merged_df)} rows")
print()

# Step 5: Create Final Dataset
print("Step 5: Creating final dataset...")
# Reorder columns for better readability
final_columns = [
    'order_id', 'user_id', 'restaurant_id', 
    'order_date', 'total_amount',
    'name', 'city', 'membership',
    'restaurant_name', 'restaurant_name_master', 'cuisine', 'rating'
]

# Select available columns (in case some don't exist)
available_columns = [col for col in final_columns if col in merged_df.columns]
final_df = merged_df[available_columns]

# Save the final dataset
output_file = os.path.join(base_path, "final_food_delivery_dataset.csv")
final_df.to_csv(output_file, index=False)
print(f"Final dataset saved to: {output_file}")
print(f"Final dataset shape: {final_df.shape[0]} rows x {final_df.shape[1]} columns")
print(f"Columns in final dataset: {final_df.columns.tolist()}")
print()

# Display sample of final dataset
print("Sample of final dataset:")
print(final_df.head(10))
print()
print("Dataset Info:")
print(final_df.info())

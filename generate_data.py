import pandas as pd
import random

data = []

categories = ['electronics', 'clothing', 'grocery']
seasons = ['normal', 'festival']

for i in range(100):
    category = random.choice(categories)
    demand = random.randint(50, 500)
    inventory = random.randint(20, 600)
    season = random.choice(seasons)

    # 🔹 New features
    competitor_price = random.randint(100, 20000)
    discount = random.randint(5, 50)
    rating = round(random.uniform(2.5, 5.0), 1)

    # 🔹 Updated pricing logic
    price = (
        demand * 10 +
        (500 - inventory) * 5 +
        competitor_price * 0.3 -
        discount * 20 +
        rating * 100
    )

    data.append([
        i, category, demand, inventory, season,
        competitor_price, discount, rating, price
    ])

df = pd.DataFrame(data, columns=[
    'product_id', 'category', 'demand', 'inventory', 'season',
    'competitor_price', 'discount', 'rating', 'price'
])

df.to_csv('data/pricing.csv', index=False)

print("Dataset with new features created!")
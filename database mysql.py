from faker import Faker
import pandas as pd
import random

fake = Faker()

people = []

for i in range(1, 23108):

    person = {
        "person_id": i,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "gender": random.choice(["Male", "Female"]),
        "age": random.randint(18, 65),
        "email": fake.unique.email(),
        "phone": fake.phone_number(),
        "city": fake.city(),
        "country": fake.country(),
        "job_title": fake.job(),
        "department": random.choice([
            "HR",
            "Finance",
            "Marketing",
            "Sales",
            "IT",
            "Operations"
        ]),
        "salary": random.randint(30000, 200000),
        "hire_date": fake.date_between(
            start_date="-10y",
            end_date="today"
        )
    }

    people.append(person)

df = pd.DataFrame(people)

df.to_csv("people_data.csv", index=False)

print("40,000 fake records generated successfully!")
import pandas as pd
from faker import Faker
import random

fake = Faker()
Faker.seed(42)


def generate_users_test():
    """
    Faker can be used to generate users in a real word scenarion such as a bank transaction use case
    """
    return {
        "id": fake.uuid4(),
        "name": fake.name(),
        "phone": fake.phone_number(),
        "birthdate" : fake.date_of_birth(minimum_age=18, maximum_age=75),
        "country": random.choice(["US","UK","Germany"]),
        "income": round(fake.pyfloat(left_digits = 10, right_digits = 2, positive = True),2)
    }

"""
Suppose we have a scenario which ingests bank transaction data, we can link customers to the bank transactions
"""
def generate_bank_users():
    return {
        "user_id": fake.uuid4(),
        "full_name": fake.name()
    }

def generate_transaction_for_users(user_id):
    return {
        "transaction_id": fake.uuid4(),
        "user_id": user_id,
        "amount": round(random.uniform(0, 10000000),2),
        "currency": random.choice(["USD","EUR","GBP","HKD"]),
        "timestamp": fake.date_time_this_year().isoformat()
    }



if __name__ == "__main__":
    users_example = generate_users_test()
    print(users_example)
    #users_df = pd.DataFrame(users_example)
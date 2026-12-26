import csv
import random
from datetime import date, timedelta

# Makes the "random" data the same every time the script runs
random.seed(42)

NUMBER_OF_CUSTOMERS = 50

FIRST_NAMES = ["Sean", "Aoife", "Liam", "Niamh", "Conor",
               "Ciara", "Darragh", "Sinead", "Patrick", "Orla"]

LAST_NAMES = ["Murphy", "Kelly", "Byrne", "Ryan", "O'Brien",
              "Walsh", "Doyle", "McCarthy", "Kennedy", "Lynch"]

OCCUPATIONS = ["Teacher", "Nurse", "Engineer", "Accountant",
               "Farmer", "Electrician", "Chef", "Retired"]

# county: (town, first part of the eircode)
COUNTIES = {
    "Dublin": ("Dublin", "D02"),
    "Cork": ("Cork", "T12"),
    "Galway": ("Galway", "H91"),
    "Limerick": ("Limerick", "V94"),
    "Kerry": ("Tralee", "V92"),
    "Mayo": ("Castlebar", "F23"),
}

PHONE_PREFIXES = ["083", "085", "086", "087", "089"]


def random_date(start_date, end_date):
    number_of_days = (end_date - start_date).days
    random_days = random.randint(0, number_of_days)
    return start_date + timedelta(days=random_days)


def make_eircode(routing_key):
    allowed_characters = "ACDEFHKNPRTVWXY0123456789"
    unique_part = ""

    for _ in range(4):
        unique_part = unique_part + random.choice(allowed_characters)

    return routing_key + " " + unique_part


def make_customers():
    customers = []

    for customer_id in range(1, NUMBER_OF_CUSTOMERS + 1):
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)

        county = random.choice(list(COUNTIES.keys()))
        town, routing_key = COUNTIES[county]

        email_name = first_name.lower() + "." + last_name.lower()
        email_name = email_name.replace("'", "")

        phone_number = random.choice(PHONE_PREFIXES)
        phone_number = phone_number + " " + str(random.randint(1000000, 9999999))

        customer = {
            "customer_id": customer_id,
            "first_name": first_name,
            "last_name": last_name,
            "date_of_birth": random_date(date(1950, 1, 1), date(2004, 12, 31)),
            "occupation": random.choice(OCCUPATIONS),
            "address_line1": str(random.randint(1, 200)) + " Main Street",
            "address_line2": "",
            "town": town,
            "county": county,
            "eircode": make_eircode(routing_key),
            "email": email_name + str(customer_id) + "@example.com",
            "phone": phone_number,
            "created_date": random_date(date(2015, 1, 1), date(2025, 12, 31)),
        }

        customers.append(customer)

    return customers

POLICY_TYPES = ["motor", "home", "travel", "life"]
NUMBER_OF_POLICIES = 100

def make_policies():
    policies = []

    for policy_id in range(1, NUMBER_OF_POLICIES + 1):
        customer_id = random.randint(1, NUMBER_OF_CUSTOMERS)
        policy_type = random.choice(POLICY_TYPES)

        inception_date = random_date(date(2020, 1, 1), date(2025, 12, 31))
        expiry_date = inception_date + timedelta(days=365)

        annual_premium = round(random.uniform(300, 2000), 2)
        policy_status = random.choice(["active", "cancelled", "lapsed"])

        if policy_status == "cancelled":
            cancellation_date = random_date(inception_date, expiry_date)
            cancellation_reason = "customer request"
        else:
            cancellation_date = ""
            cancellation_reason = ""

        policy = {
            "policy_id": policy_id,
            "customer_id": customer_id,
            "policy_type": policy_type,
            "inception_date": inception_date,
            "expiry_date": expiry_date,
            "annual_premium": annual_premium,
            "policy_status": policy_status,
            "cancellation_date": cancellation_date,
            "cancellation_reason": cancellation_reason,
        }

        policies.append(policy)

    return policies

CLAIM_CAUSES = ["theft", "fire", "collision", "water damage", "storm"]
NUMBER_OF_CLAIMS = 200

def make_claims(policies):
    claims = []

    for claim_id in range(1, NUMBER_OF_CLAIMS + 1):
        policy = random.choice(policies)
        policy_id = policy["policy_id"]

        date_of_loss = random_date(policy["inception_date"], policy["expiry_date"])
        date_reported = date_of_loss + timedelta(days=random.randint(0, 60))

        claim_cause = random.choice(CLAIM_CAUSES)
        claim_status = random.choice(["open", "under review", "closed"])
        claim_amount = round(random.uniform(200, 20000), 2)

        if claim_status == "closed":
            paid_percentage = random.uniform(0.5, 1.0)
            amount_paid = round(claim_amount * paid_percentage, 2)
            closed_date = date_reported + timedelta(days=random.randint(10, 120))
        else:
            amount_paid = ""
            closed_date = ""

        claim = {
            "claim_id": claim_id,
            "policy_id": policy_id,
            "date_of_loss": date_of_loss,
            "date_reported": date_reported,
            "claim_cause": claim_cause,
            "claim_status": claim_status,
            "claim_amount": claim_amount,
            "amount_paid": amount_paid,
            "closed_date": closed_date,
        }

        claims.append(claim)

    return claims

def write_csv(file_path, rows):
    column_names = list(rows[0].keys())

    with open(file_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=column_names)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    customers = make_customers()
    write_csv("data/customers.csv", customers)
    print("Created", len(customers), "customers")

    policies = make_policies()
    write_csv("data/policies.csv", policies)
    print("Created", len(policies), "policies")

    claims = make_claims(policies)
    write_csv("data/claims.csv", claims)
    print("Created", len(claims), "claims")

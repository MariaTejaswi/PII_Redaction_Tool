from faker import Faker


class PIIReplacer:

    def __init__(self):

        self.fake = Faker("en_IN")

        # Ensures same original value
        # gets same replacement everywhere
        self.mapping = {}


    def get_replacement(self, value, entity_type):

        key = (value.lower().strip(), entity_type)

        if key in self.mapping:
            return self.mapping[key]

        replacement = self.generate_fake(
            value,
            entity_type
        )

        self.mapping[key] = replacement

        return replacement


    def generate_fake(self, value, entity_type):

        if entity_type == "PERSON":
            return self.fake.name()

        elif entity_type == "EMAIL":

            # Create consistent realistic email
            name = self.fake.user_name()
            return name + "@example.com"

        elif entity_type == "PHONE":

            return "+91 " + str(
                self.fake.random_int(
                    min=6000000000,
                    max=9999999999
                )
            )

        elif entity_type == "COMPANY":
            return self.fake.company()

        elif entity_type == "ADDRESS":
            return self.fake.address().replace(
                "\n",
                ", "
            )

        elif entity_type == "DOB":
            return self.fake.date_of_birth(
                minimum_age=18,
                maximum_age=70
            ).strftime("%d/%m/%Y")

        elif entity_type == "IP_ADDRESS":
            return self.fake.ipv4()

        elif entity_type == "SSN":
            return self.fake.ssn()

        elif entity_type == "CREDIT_CARD":
            return self.fake.credit_card_number()

        return "[REDACTED]"
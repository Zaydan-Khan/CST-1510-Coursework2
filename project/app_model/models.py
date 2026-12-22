
"""
models.py - Classes representing wildlife records.
"""


class WildlifeRecord:

    def __init__(self, species, date, location):

        self.species = species
        self.date = date
        self.location = location

    def display_info(self):

        return f"{self.species} - {self.location}"


class AnimalCase(WildlifeRecord):

    def __init__(self, species, date, location, condition, notes):

        super().__init__(species, date, location)

        self.condition = condition
        self.notes = notes
        self.status = "Open"

    def to_dict(self):

        return {
            "species": self.species,
            "date": self.date,
            "location": self.location,
            "condition": self.condition,
            "notes": self.notes
        }


class HistoricalStranding(WildlifeRecord):

    def __init__(
        self, species, date, location,
        database_number, sex, age_class
    ):

        super().__init__(species, date, location)

        self.database_number = database_number
        self.sex = sex
        self.age_class = age_class

    def display_info(self):

        return (
            f"NOAA Record: {self.database_number} | "
            f"{self.species} | {self.location}"
        )

"""
Validation Dataset
Known confirmed exoplanets used to validate the pipeline.
"""

VALIDATION_TARGETS = [

    {
        "name": "WASP-126 b",
        "tic": "TIC 25155310",
        "sector": 1,
        "expected": "Confirmed Planet",
        "published_period": 3.2879
    },

    {
        "name": "L 98-59 c",
        "tic": "TIC 307210830",
        "sector": 2,
        "expected": "Confirmed Planet",
        "published_period": 3.6904
    },

    {
        "name": "Pi Mensae c",
        "tic": "TIC 261136679",
        "sector": 1,
        "expected": "Confirmed Planet",
        "published_period": 6.2679
    }
]
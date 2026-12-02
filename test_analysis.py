from analysis import classify_humidity
from analysis import calculate_statistics
from analysis import find_max_high


# Test 1: classificazione

assert classify_humidity(39) == "low"
assert classify_humidity(40) == "medium"
assert classify_humidity(70) == "medium"
assert classify_humidity(71) == "high"

print("Test 1 superato: classificazione")


# Test 2: statistiche

data = [
    {"station": "S01", "humidity": 30},
    {"station": "S01", "humidity": 50},
    {"station": "S01", "humidity": 60},
    {"station": "S01", "humidity": 70},
    {"station": "S01", "humidity": 80},

    {"station": "S02", "humidity": 50},
    {"station": "S02", "humidity": 60},
    {"station": "S02", "humidity": 80},
    {"station": "S02", "humidity": 85},
    {"station": "S02", "humidity": 90},

    {"station": "S03", "humidity": 20},
    {"station": "S03", "humidity": 30},
    {"station": "S03", "humidity": 50},
    {"station": "S03", "humidity": 60},
    {"station": "S03", "humidity": 80}
]

results = calculate_statistics(data)

expected = {
    "S01": (1, 3, 1, 20.0, 60.0, 20.0),
    "S02": (0, 2, 3, 0.0, 40.0, 60.0),
    "S03": (2, 2, 1, 40.0, 40.0, 20.0)
}

assert len(results) == 3

for row in results:
    actual = (
        row["n_low"],
        row["n_medium"],
        row["n_high"],
        row["pct_low"],
        row["pct_medium"],
        row["pct_high"]
    )

    assert actual == expected[row["station"]]

print("Test 2 superato: statistiche")


# Test 3: stazione con maggiore percentuale

assert find_max_high(results) == "S02"

print("Test 3 superato: ricerca massimo")


# Test 4: gestione della parita

equal_results = [
    {"station": "S02", "pct_high": 60.0},
    {"station": "S01", "pct_high": 60.0}
]

assert find_max_high(equal_results) == "S01"

print("Test 4 superato: gestione parita")


# Test 5: assenza di dati

assert calculate_statistics([]) == []
assert find_max_high([]) is None

print("Test 5 superato: assenza di dati")


print("\nTutti i test sono stati superati!")
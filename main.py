
import csv
from analysis import calculate_statistics, find_max_high


# 1. Lettura del CSV

def read_csv(path):
    data = []

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append({
                "date": row["date"],
                "station": row["station"],
                "humidity": int(row["humidity"])
            })

    return data


# 2. Filtraggio per data

def filter_dates(data, start, end):
    filtered_data = []

    for row in data:

        if start and row["date"] < start:
            continue

        if end and row["date"] > end:
            continue

        filtered_data.append({
            "station": row["station"],
            "humidity": row["humidity"]
        })

    return filtered_data


# 3. Salvataggio del CSV di output

def save_csv(path, results):

    fields = [
        "station",
        "n_low",
        "n_medium",
        "n_high",
        "pct_low",
        "pct_medium",
        "pct_high"
    ]

    with open(path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for row in results:
            formatted_row = row.copy()

            formatted_row["pct_low"] = f'{row["pct_low"]:.2f}'
            formatted_row["pct_medium"] = f'{row["pct_medium"]:.2f}'
            formatted_row["pct_high"] = f'{row["pct_high"]:.2f}'

            writer.writerow(formatted_row)


# 4. Visualizzazione delle statistiche

def print_results(results):

    for row in results:

        print(f'\nStazione: {row["station"]}')

        print(
            f'Umidita bassa: {row["n_low"]} '
            f'({row["pct_low"]:.2f}%)'
        )

        print(
            f'Umidita media: {row["n_medium"]} '
            f'({row["pct_medium"]:.2f}%)'
        )

        print(
            f'Umidita alta: {row["n_high"]} '
            f'({row["pct_high"]:.2f}%)'
        )


# 5. Programma principale

def main():

    path = input(
        "Inserisci il percorso del file CSV: "
    ).strip()

    try:
        data = read_csv(path)

    except FileNotFoundError:
        print("Errore: file CSV non trovato.")
        return

    except (KeyError, ValueError):
        print("Errore: formato del CSV non valido.")
        return

    start = input(
        "Inserisci la data iniziale (YYYY-MM-DD), oppure Invio: "
    ).strip()

    end = input(
        "Inserisci la data finale (YYYY-MM-DD), oppure Invio: "
    ).strip()

    filtered_data = filter_dates(data, start, end)

    if not filtered_data:
        print("Nessuna misurazione nell'intervallo selezionato.")
        return

    results = calculate_statistics(filtered_data)

    max_station = find_max_high(results)

    print_results(results)

    print(
        "\nStazione con maggiore percentuale "
        f"di umidita alta: {max_station}"
    )

    output_path = input(
        "\nInserisci il percorso del CSV di output: "
    ).strip()

    save_csv(output_path, results)

    print("Risultati salvati correttamente.")


if __name__ == "__main__":
    main()

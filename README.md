# Travel Planner System

Plan a trip in Oman from the terminal. Search by city, region or destination code, add stops and check the total cost in Omani rials (OMR).

## Run the program

Open a terminal in the project folder. You only need Python 3.

```sh
python3 planner.py
```

On Windows, you can use `py planner.py`. The itinerary stays in memory until you exit.

## Try a five-day trip

1. Choose **3** and enter `D01` for Muscat. Enter `2` days.
2. Choose **3** again and enter `D02` for Nizwa. Enter `3` days.
3. Choose **4** to see the stops. Choose **7** to see the total.

```text
Total cost: 110 OMR
Total duration: 5 days
```

Muscat costs 25 OMR per day in this example and Nizwa costs 20. Two days in Muscat cost 50 OMR and three in Nizwa cost 60 OMR. The program uses fixed sample rates for all four destinations.

To change a stop, use **5** to edit its duration or **6** to remove it. Enter the trip number shown in the itinerary. Choose **8** to exit.

## Run the tests

```sh
python3 -m unittest -v
```

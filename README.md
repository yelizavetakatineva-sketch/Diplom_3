# Diplom_3

Automated UI tests for the Stellar Burgers web application.

## Tested Functionality

### Main Page

- Navigation to the Constructor;
- Navigation to the Order Feed;
- Opening the ingredient details modal by clicking on an ingredient;
- Closing the ingredient details modal;
- Verifying that the ingredient counter increases after adding an ingredient to an order.

### Order Feed

- Verifying that the "Completed all time" counter increases after creating a new order;
- Verifying that the "Completed today" counter increases after creating a new order;
- Verifying that a new order number appears in the "In Progress" section after placing an order.

Tests are executed in Google Chrome and Mozilla Firefox using the Page Object pattern. Allure is used for test reporting.

## Project Structure

- `pages/` — Page Object classes, page methods, and locators;
- `tests/` — UI tests;
- `conftest.py` — browser and test user fixtures;
- `helpers.py` — test user data generation;
- `urls.py` — page and API URLs;
- `allure_results/` — Allure test execution results;
- `requirements.txt` — project dependencies.

## Installing Dependencies

```bash
python3 -m pip install -r requirements.txt
```

## Running Tests

```bash
python3 -m pytest -v
```

## Generating Allure Results

```bash
python3 -m pytest --alluredir=allure_results
```

## Viewing the Allure Report

```bash
allure serve allure_results
```
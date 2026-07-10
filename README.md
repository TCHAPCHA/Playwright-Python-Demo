# Playwright UI Automation Demo

A sample UI automation project built with **Python**, **Playwright**, and **Pytest** using the **Page Object Model (POM)** design pattern.

## Features

* UI automation with Playwright
* Page Object Model (POM)
* Pytest fixtures
* Readable and reusable test structure
* Positive and negative login scenarios
* Add product to cart scenario

## Project Structure

```text
pages/
    base_page.py
    login_page.py
    inventory_page.py
    cart.page.py

tests/
    conftest.py
    test_login.py
    test_cart.py
```

## Technologies

* Python
* Playwright
* Pytest

## Test Scenarios

* Successful login
* Invalid login
* Login validation
* Add product to cart

## Installation

```bash
pip install -r requirements.txt
playwright install
```

## Run Tests

Run all tests:

```bash
pytest
```

Run tests with browser visible:

```bash
pytest --headed
```

Run tests with slow motion:

```bash
pytest --headed --slowmo 500
```

## Project Goal

This project demonstrates my experience with Playwright UI automation, Page Object Model architecture, and Pytest fixtures while following clean and maintainable code practices.

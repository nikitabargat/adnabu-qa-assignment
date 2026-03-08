# AdNabu QA Assignment

This repository contains the solution for the QA Engineer assignment.

## Contents

1. Manual Test Cases for:
   - Product Search
   - Add to Cart

2. Selenium Automation Script:
   - Search for a product
   - Add the product to cart

## Tech Stack

Python  
Selenium WebDriver  
Pytest

---

## Setup Instructions

1. Clone the repository

git clone https://github.com/nikitabargat/adnabu-qa-assignment.git

2. Navigate to project folder

cd adnabu-qa-assignment

3. Create virtual environment

python -m venv venv

4. Activate virtual environment

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

5. Install dependencies

pip install -r requirements.txt

---

## Run the Test

Execute:

pytest .\tests\test_search_add_cart.py

The script will:

1. Open the store
2. Unlock the password page
3. Search for "Snowboard"
4. Select the first product
5. Add it to the cart

---

## Store Details

Store URL:
https://adnabu-store-assignment1.myshopify.com

Password:
AdNabuQA

## Test Report
A sample test execution report generated using pytest-html is included in the repository as `report.html`.
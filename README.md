# Shopify Checkout Bot 🤖

This Python script uses **Selenium** to automate the process of finding a specific product on a Shopify store, navigating to the checkout page, and filling in the shipping and contact information.

***

## Description

The bot performs the following actions:
1.  Opens the specified Shopify store.
2.  Searches for a product using a name from your environment variables.
3.  Clicks on the product based on its unique HTML ID.
4.  Initiates the "Buy It Now" process to go directly to checkout.
5.  Fills out the email, name, address, and phone number fields.
6.  Stops before final payment submission for safety.

***

## Prerequisites

Before you begin, ensure you have the following installed:
* **Python 3.x**
* **Google Chrome** browser
* **ChromeDriver**: The version must match your installed Google Chrome version. You can download it [here](https://googlechromelabs.github.io/chrome-for-testing/).

***

## ⚙️ Setup & Installation

1.  **Clone or Download:**
    Get the script files onto your local machine.

2.  **Install Dependencies:**
    Install the necessary Python packages by running the following command in your terminal:
    ```bash
    pip install -r requirements.txt
    ```
    *If you don't have a `requirements.txt` file, create one with the following content:*
    ```
    selenium
    python-dotenv
    ```

3.  **Create the Environment File:**
    Create a file named `.env` in the same directory as the script. This file will securely store all your personal information and product details. **Do not share this file.**

    Copy and paste the following into your `.env` file and fill in your own details:
    ```env
    # Product Details
    PRODUCT_NAME="Ceremonial Grade Matcha"
    PRODUCT_ID="Product-template--16629986361582__main-7164964634862"

    # Personal Information
    EMAIL="your_email@example.com"
    FIRSTNAME="Juan"
    LASTNAME="Dela Cruz"
    ADDRESS1="123 Sampaguita Street"
    ADDRESS2="Barangay Poblacion"
    CITY="Makati City"
    POSTALCODE="1210"
    PHONE="09171234567"
    ```
    > **Note:** The `PRODUCT_ID` is a specific HTML element ID from the website's source code. You may need to use your browser's "Inspect" tool to find the correct ID for the product you want to select.

***

## ▶️ How to Run

Once the setup is complete, you can run the script with this simple command:

```bash
python bot.py

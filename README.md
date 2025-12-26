# Website Availability Dashboard
A simple, concurrent web application for checking if multiple websites are online or offline in real-time.

## What it does
This tool provides a central dashboard to monitor website health. Key features include:

* **Concurrent Checking**: Uses multi-threading to check multiple websites simultaneously, making it much faster than checking one-by-one.

* **URL Normalization**: Automatically formats inputs (e.g., google.com) to a standard https://www. format.

* **Instant Feedback**: Displays results in a clean table with status codes and success summaries.

## Setup & Installation
1. **Install Dependencies**: Make sure you have Python installed, then run:

    ```Bash
    pip install streamlit requests
    ```
2. **Save the Script**: Save the code as `app.py`.

3. **Run the Dashboard**: Execute the following command in your terminal:
    ```bash
    streamlit run app.py
    ```

## Usage
* Enter a list of domains or URLs in the text box (one per line).

* Click "Run Availability Check".

* The table will update to show whether each site is Online, Offline, or returning a specific Error Code.
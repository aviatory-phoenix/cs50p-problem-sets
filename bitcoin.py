# Importing any necessary modules
import requests
import sys
try:
    # Requests the relevant API for a response
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=962ed9a05d54e7dbbb963d4bbda8929dccaff72059440f9f081e7777ae2ff7d1")
    # Converts the response to JSON format
    response = response.json()
    # Transfers the value of the "data" key in response to a variable called data
    data = response["data"]
    # Iterates over all the keys in data
    for key in data:
        # Stores the price in usd for one bitcoin as a float
        if key == "priceUsd":
            bitcoin_to_usd = float(data[key])
            break
    # Gets the number of bitcoins from the user via CLI
    try:
        bitcoin_num = float(sys.argv[1])
    # Missing or non-numeric command-line arguments cause the program
    # to hault with an appropriate error message
    except IndexError:
        sys.exit("Missing command-line argument")
    except ValueError:
        sys.exit("Command-line argument is not a number")
    # Prints the price of the entered number of bitcoins in usd,
    # formatted to 4 decimal places with a thousands separator
    print(f"${bitcoin_num * bitcoin_to_usd:,.4f}")
# Exceptions while handling the request
except requests.RequestException:
    print("There was an ambiguous exception that occurred while handling your request")

except requests.ConnectionError:
    print("A Connection error occurred")

except requests.HTTPError:
    print("An HTTP error occurred")

except requests.TooManyRedirects:
    print("Too many redirects")

except requests.ConnectTimeout:
    print("The request timed out while trying to connect to the remote server")
    print("Requests that produced this error are safe to retry")

except requests.ReadTimeout:
    print("The server did not send any data in the allotted amount of time")

except requests.Timeout:
    print("The request timed out")
    print("Catching this error will catch both ConnectTimeout and ReadTimeout errors")

except requests.JSONDecodeError:
    print("Couldn’t decode the text into json")



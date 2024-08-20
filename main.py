import requests


def randNumFacts():
    url = "http://numbersapi.com/random/trivia"
    # send a GET request
    response = requests.get(url)
    # check if request is sucess
    if response.status_code == 200:
        print(f"Random Number Trivia: {response.text}")
    else:
        print(f"Failed to retrieve trivia. Status code: {
              response.status_code}")


def main():
    randNumFacts()


main()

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


def userInput():
    play = True

    while play:
        userChoice = input("Type 'fact' or type 'exit' to quit: ").lower()
        if userChoice in ["exit", "quit"]:
            play = False
        elif userChoice == "fact":
            randNumFacts()

        else:
            print("wrong input")
            # userChoice = input("Type 'fact' or type 'exit' to quit: ").lower()


def main():
    userInput()


main()

import requests


# dicitionary to hold the list of apis
apiChoices = {
    "number": "http://numbersapi.com/random/trivia",
    "cat": "https://catfact.ninja/fact?max_length=55",
    "dog": "https://dog-api.kinduff.com/api/facts?max_length=55",
    "trivia": "https://opentdb.com/api.php?amount=2&category=20",
    "randFact": "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en",
    "onThisDay": "https://history.muffinlabs.com/date"
}


def PrintFacts(chosen):
    if chosen == "cat":
        # get url
        url = apiChoices[chosen]
        # send requestion
        response = requests.get(url)
        # convert to python
        factData = response.json()
        # formate
        factSentence = f"{factData['fact']}"
        return factSentence

    elif chosen == "dog":
        # get url
        url = apiChoices[chosen]
        # send requestion
        response = requests.get(url)
        # convert to python
        factData = response.json()
        # formate
        factSentence = f"{factData['facts'][0]}"
        return factSentence

    # fix fact it reutns NONE
    elif chosen == "useless fact" or chosen == "fact" or chosen == "useless":
        chosen = "randFact"
        # get url
        url = apiChoices[chosen]
        # send requestion
        response = requests.get(url)
        # convert to python
        factData = response.json()
        # formate
        factSentence = f"{factData['text']}"
        return factSentence

    elif chosen == "fact of the day" or chosen == "dayh":
        chosen = "onThisDay"
        # get url
        url = apiChoices[chosen]
        # send requestion
        response = requests.get(url)
        # convert to python
        factData = response.json()
        firstEvent = factData['data']['Events'][0]
        # formate
        factSentence = f" Year: {firstEvent['year']}  Event: {firstEvent['text']}"
        return factSentence

    elif chosen == "trivia":
        url = apiChoices[chosen]
        response = requests.get(url)
        factData = response.json()

        question = factData["results"][0]["question"]
        answer = factData["results"][0]["correct_answer"]

        factSentence = f"Trivia Question: {question}\nAnswer: {answer}"
        return factSentence

    elif chosen == "number":
        url = apiChoices[chosen]
        # send requestion
        response = requests.get(url)
        return response.text


def getFacts(userCategory):
    # choose from categories
    if userCategory in apiChoices:
        url = apiChoices[userCategory]
        response = requests.get(url)
        # check if success
        if response.status_code == 200:
            return PrintFacts(userCategory)
        else:
            return "Failed to retrieve fact. Try again."

    elif userCategory == "useless fact" or userCategory == "fact" or userCategory == "useless":
        url = apiChoices["randFact"]
        response = requests.get(url)
        if response.status_code == 200:
            return PrintFacts(userCategory)
        else:
            return "failed"

    elif userCategory == "fact of the day" or userCategory == "dayh":
        url = apiChoices["onThisDay"]
        response = requests.get(url)
        if response.status_code == 200:
            return PrintFacts(userCategory)
        else:
            return "failed"

    else:
        return "Invalid choice, please choose a valid category"


def randNumFacts():
    url = "http://numbersapi.com/random/trivia"
    # send a GET request
    response = requests.get(url)
    # check if request is sucess
    if response.status_code == 200:
        print(f"Random Number Trivia: {response.text}")
    else:
        print(f"Failed to retrieve trivia. Status code: {response.status_code}")


def userInput():
    play = True
    print("\033[1mWelcome to random fact\033[0")
    while play:
        # bold formating \033[1m

        print("\nType to choose from available categories: number, cat, dog, trivia, useless Fact or useless, Fact of the day or dayh ")
        userChoice = input("choose a category or type 'exit' to quit: ").lower()
        if userChoice in ["exit", "quit"]:
            play = False
        else:
            factResult = getFacts(userChoice)
            print(f"\n {factResult}\n")


def main():
    userInput()


main()
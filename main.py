import requests

url = "https://official-joke-api.appspot.com/random_joke"

def get_random_joke():
    #send GET request to API
    response = requests.get(url)

    if response.status_code == 200:
        joke_data = response.json() #convert into readable format

        print(f"{joke_data['setup']} - {joke_data['punchline']}")
    else:
        return "Failed To retrive joke"
    
def main():
    print("Welcome to dryest joke generator")

    while True:
        user_input = input("Press enter to get a new joke or type 'q' to quit ")

        if user_input == "q":
            print("Goodbye never come again!")
            break

        get_random_joke()
    
main()
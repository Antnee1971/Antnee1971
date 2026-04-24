import requests

def fetch_joke(joke_type="Any"):
    try:
        url = f"https://v2.jokeapi.dev/joke/{joke_type}"
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad status codes
        
        joke_data = response.json()
        if joke_data['type'] == 'single':
            return joke_data['joke']
        elif joke_data['type'] == 'twopart':
            return f"{joke_data['setup']} - {joke_data['delivery']}"
    except requests.exceptions.RequestException as e:
        return f"Error fetching joke: {str(e)}"

def main():
    joke_types = ["Programming", "Misc", "Dark", "Pun", "Spooky", "Christmas"]
    while True:
        user_input = input("Enter a joke type (Programming, Misc, Dark, Pun, Spooky, Christmas) or 'exit' to quit: ")
        if user_input.lower() == 'exit':
            break
        elif user_input in joke_types:
            joke = fetch_joke(user_input)
            print(joke)
        else:
            print("Invalid joke type. Please try again.")

if __name__ == "__main__":
    main()
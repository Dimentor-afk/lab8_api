import requests

def get_quote():
    url = "https://zenquotes.io/api/random"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()[0]

        print("\nВипадкова цитата:")
        print(f"\"{data['q']}\"")
        print(f"— {data['a']}")

    except Exception as e:
        print("Помилка:", e)


if __name__ == "__main__":
    get_quote()
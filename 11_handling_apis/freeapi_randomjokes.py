import requests

def fetch_random_jokes_freeapi():
    url = "https://api.freeapi.app/api/v1/public/randomjokes/joke/random"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    if data["success"] and "data" in data:
        jokes_data = data["data"]
        jokescontent = jokes_data["content"]
        return jokescontent
    else:
        raise Exception("Failed to fetch any jokes.")
    

def main():
    try: 
        jokescontent = fetch_random_jokes_freeapi()
        print(f"Content: {jokescontent}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()
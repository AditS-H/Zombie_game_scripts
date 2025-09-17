import threading
import requests

# Function to make a request to the given URL
def make_request(url):
    try:
        response = requests.get(url)
        print(f"Response Code: {response.status_code} for URL: {url}")
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")

# Main function to create threads
def main(url, num_requests):
    threads = []
    
    for i in range(num_requests):
        thread = threading.Thread(target=make_request, args=(url,))
        threads.append(thread)
        thread.start()

    # Wait for all threads to complete
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    target_url = "http://your-url-here.com"  # Replace with your URL
    number_of_requests = 10  # Adjust the number of requests as needed
    main(target_url, number_of_requests)
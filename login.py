from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time

# Attach to running Chrome
options = Options()
options.debugger_address = "127.0.0.1:9222"

driver = webdriver.Chrome(options=options)

# Wait in case the page is still loading
time.sleep(3)

# Grab the currently open page
soup = BeautifulSoup(driver.page_source, "lxml")
print("Page title:", soup.title.text)

# Find all elements with class "league"
league_buttons = soup.find_all(class_="league")

league_names = []
for league in league_buttons:
    # Find the span with class "name" inside the league button
    name_span = league.find("span", class_="name")
    if name_span:
        league_names.append(name_span.get_text(strip=True))

print("League names:", league_names)

while True:
    # Re-pull the league buttons and names
    soup = BeautifulSoup(driver.page_source, "lxml")
    league_buttons = soup.find_all(class_="league")
    league_names = []
    for league in league_buttons:
        name_span = league.find("span", class_="name")
        if name_span:
            league_names.append(name_span.get_text(strip=True))

    # Display the leagues with numbers
    print("\nAvailable leagues:")
    for idx, name in enumerate(league_names):
        print(f"{idx}: {name}")
    
    # Ensure the page is scrolled to the top so options are visible/clickable
    try:
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.2)
    except Exception as e:
        print(f"Scroll-to-top failed: {e}")

    # Ask user to select a league
    try:
        choice = int(input("Enter the number of the league to select (or Ctrl+C to exit): "))
        if choice < 0 or choice >= len(league_buttons):
            print("Invalid choice. Please try again.")
            continue
    except ValueError:
        print("Please enter a valid number.")
        continue

    # Find the corresponding element in the DOM and click it
    # We'll use Selenium to find the element by its text
    try:
        # Find all elements with class "league" using Selenium
        selenium_league_buttons = driver.find_elements("class name", "league")
        if choice < len(selenium_league_buttons):
            # Make sure the element is in view before clicking
            try:
                driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});", selenium_league_buttons[choice])
                time.sleep(0.2)
            except Exception as e:
                print(f"Scroll element into view failed: {e}")
            selenium_league_buttons[choice].click()
            print(f"Clicked league: {league_names[choice]}")
            time.sleep(2)  # Wait for the page to update
        else:
            print("Could not find the league button in Selenium. Try again.")
    except Exception as e:
        print(f"Error clicking league: {e}")

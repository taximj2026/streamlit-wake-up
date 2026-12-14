import time
from playwright.sync_api import sync_playwright

# നിങ്ങളുടെ Streamlit വെബ്സൈറ്റിന്റെ ലിങ്ക് ഇവിടെ നൽകുക
URL = "https://taxiservisemj-x9meaffucvbt6tjijxrd6d.streamlit.app/"

def open_site():
    with sync_playwright() as p:
        # വെർച്വൽ Chrome ബ്രൗസർ തുറക്കുന്നു
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print(f"വെബ്സൈറ്റ് തുറക്കുന്നു: {URL}")
        page.goto(URL, timeout=60000)
        
        # വെബ്സൈറ്റും അതിലെ Supabase ഡാറ്റയും പൂർണ്ണമായി ലോഡ് ആകാൻ 15 സെക്കൻഡ് കാത്തിരിക്കുന്നു
        time.sleep(15)
        
        # ആപ്പ് ഉറങ്ങിക്കിടക്കുകയാണെങ്കിൽ 'Yes, get this app back up!' ബട്ടൺ ക്ലിക്ക് ചെയ്യുന്നു
        wake_btn = page.locator("button:has-text('Yes, get this app back up!')")
        if wake_btn.is_visible():
            print("ആപ്പ് സ്ലീപ്പ് മോഡിലാണ്, ഉണർത്തുന്നു...")
            wake_btn.click()
            time.sleep(30) # ആപ്പ് റീസ്റ്റാർട്ട് ആയി Supabase കണക്ട് ആകാൻ കാത്തിരിക്കുന്നു
            
        print("വെബ്സൈറ്റ് വിജയകരമായി ലോഡ് ചെയ്തു!")
        browser.close()

if __name__ == "__main__":
    open_site()
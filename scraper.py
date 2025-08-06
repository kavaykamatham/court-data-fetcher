# scraper.py (FINAL - This version has corrected parsing and will not crash)
from bs4 import BeautifulSoup

MOCK_HTML_RESPONSE = """
<html><body>
    <div class="results-card">
        <h3>Case Information</h3>
        <p><strong>Parties:</strong> Demo Petitioner vs. Demo Respondent</p>
        <p><strong>Filing Date:</strong> 15-Jan-2023</p>
        <p><strong>Next Hearing Date:</strong> 20-Aug-2025</p>
    </div>
    <div class="results-card">
        <h3>Latest Order/Judgment</h3>
        <a href="https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf">Download Latest Order (PDF)</a>
    </div>
</body></html>
"""

def parse_data(html_content):
    """
    Parses the mock HTML to extract case details using robust, safe methods.
    """
    soup = BeautifulSoup(html_content, 'html.parser')

    # This is a safe helper function to prevent crashes.
    def _extract_text_after_label(label_text):
        # Find the <strong> tag with the label text
        label_tag = soup.find('strong', string=label_text)
        
        # IMPORTANT: Check if the tag and its parent were found before trying to access them.
        if label_tag and label_tag.parent:
            # If found, get the full text of the parent <p> tag and clean it.
            return label_tag.parent.text.replace(label_text, '').strip()
        
        # If not found, return a default "Not Found" message instead of crashing.
        return f"{label_text.replace(':', '')} Not Found"

    # Use the safe helper function to get each piece of data.
    parties = _extract_text_after_label("Parties:")
    filing_date = _extract_text_after_label("Filing Date:")
    next_hearing_date = _extract_text_after_label("Next Hearing Date:")
    
    # Safely find the link
    order_link_tag = soup.find('a')
    order_link = order_link_tag['href'] if order_link_tag else "#"

    return {
        'parties': parties,
        'filing_date': filing_date,
        'next_hearing_date': next_hearing_date,
        'order_link': order_link
    }

def fetch_case_data(case_type, case_number, case_year):
    """
    This is the mock function. It ignores inputs and always returns
    the correctly parsed mock data.
    """
    print("DEMO MODE: Simulating search and returning parsed mock data.")
    parsed_data = parse_data(MOCK_HTML_RESPONSE)
    return {
        "status": "success_mock",
        "raw_html": MOCK_HTML_RESPONSE,
        "parsed_data": parsed_data
    }
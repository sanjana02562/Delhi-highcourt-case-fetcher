def fetch_case_data(case_type, case_number, filing_year):
    # Simulated data for demonstration
    if case_type.upper() == "CS" and case_number == "308" and filing_year == "2018":
        return {
            "parties": "John Doe vs. State of Delhi",
            "filing_date": "01-01-2018",
            "next_hearing": "15-08-2025",
            "pdf_link": "https://example.com/order308.pdf"
        }, "<html>Mock debug HTML</html>"

    # If not matched, show error
    raise Exception("Case not found or structure changed")

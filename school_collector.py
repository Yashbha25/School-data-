import pandas as pd

def collect_schools():
    data = [{
        'School':'The Brearley School',
        'City':'New York',
        'Category':'Private Schools',
        'Website':'brearley.org',
        'Description':'All-girls K-12 school',
        'Verification Status':'Verified',
        'Address':'610 East 83rd Street, New York, NY 10028',
        'Phone':'(212) 744-8582'
    }]

    pd.DataFrame(data).to_excel('Completed_Schools.xlsx', index=False)

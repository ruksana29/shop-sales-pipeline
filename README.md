# shop-sales-pipeline
My first step into learning and practicing what data engineering really is. Cleaning small messy data and loading it into a database to understand what data engineering practically is.

**What I did**
I started with a messy shop sales CSV file. It had missing values, wrong formats, and duplicate rows - like real data does.
I built a small Python pipeline to:
1. Read the CSV file
2. Clean the data - handle missing values, fix types, remove duplicates
3. Load the clean data into a SQLite database
4. Check that the data actually landed correctly

**What I learned**
- Real data is never clean
- Cleaning is most of the work
- A pipeline is just: Extract -> Clean -> Load
- SQLite is a good place to start before moving to bigger databases

**Tech used**
- Python
- Pandas
- SQLite

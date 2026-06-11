from school_collector import collect_schools
from validator import validate_data

def main():
    collect_schools()
    validate_data()
    print("School data collection complete")

if __name__ == "__main__":
    main()

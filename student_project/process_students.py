import csv
import json
import requests

def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"

def read_student_csv(filename):
    students_list = []
    
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            math = int(row["math"])
            science = int(row["science"])
            english = int(row["english"])
            
            total = math + science + english
            average = round(total / 3, 2)
            grade = get_grade(average)
            
            student_record = {
                "id": int(row["id"]),
                "name": row["name"],
                "marks": {
                    "math": math,
                    "science": science,
                    "english": english
                },
                "total": total,
                "average": average,
                "grade": grade
            }
            students_list.append(student_record)
            
    return students_list

def fetch_extra_info(student_id):
    # Corrected full API URL:
    url = f"https://typicode.com{student_id}"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return {
                "email": data.get("email"),
                "city": data.get("address", {}).get("city")
            }
    except requests.RequestException:
        pass
        
    return {"email": "N/A", "city": "N/A"}

def main():
    students = read_student_csv("students.csv")
    
    for student in students:
        extra_data = fetch_extra_info(student["id"])
        student["contact_info"] = extra_data
        
    with open("final_students.json", mode="w", encoding="utf-8") as json_file:
        json.dump(students, json_file, indent=4)
        
    print("Done! Combined data saved to 'final_students.json'.")

if __name__ == "__main__":
    main()

import os
import csv
import json

# --- Practice 6: Classes ---

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        print(f"Error: {self.filename} not found. Please download the file from LMS.")
        return False

    def create_output_folder(self, folder='output'):
        papka = folder
        print("Checking output folder...")
        if os.path.exists(papka): print(f"Output folder already exists: {papka}/")
        else:
            os.makedirs(papka)
            print(f"Output folder created: {papka}/")


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, encoding='utf-8') as faylik:
                chitalochka = csv.DictReader(faylik)
                self.students = list(chitalochka)
            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found. Please check the filename.")
            return []
        except Exception as oshibka:
            print(f"Error: {oshibka}")
            return []

    def preview(self, n=5):
        print(f"First {n} rows:")
        print("-" * 30)
        for stud in self.students[:n]:
            print(f"{stud['student_id']} | {stud['age']} | {stud['gender']} | {stud['country']} | GPA: {stud['GPA']}")
        print("-" * 30)


# --- Practice 4 & 6: Data Analysis (Variant C) ---

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        malo_spit_gpa = []
        norm_spit_gpa = []

        for stud in self.students:
            try:
                son = float(stud['sleep_hours'])
                otsenka = float(stud['GPA'])
                
                if son < 6: malo_spit_gpa.append(otsenka)
                else: norm_spit_gpa.append(otsenka)
            except ValueError:
                print(f"Warning: could not convert value for student {stud['student_id']} — skipping row.")
                continue

        srednee_malo = sum(malo_spit_gpa) / len(malo_spit_gpa)
        srednee_norm = sum(norm_spit_gpa) / len(norm_spit_gpa)
        raznica = abs(srednee_norm - srednee_malo)

        self.result = {
            "analysis": "Sleep vs GPA",
            "total_students": len(self.students),
            "low_sleep": {"students": len(malo_spit_gpa), "avg_gpa": round(srednee_malo, 2)},
            "high_sleep": {"students": len(norm_spit_gpa), "avg_gpa": round(srednee_norm, 2)},
            "gpa_difference": round(raznica, 2)
        }
        return self.result

    def print_results(self):
        rez = self.result
        print("=" * 30)
        print("ANALYSIS RESULT")
        print("=" * 30)
        print(f"Analysis : {rez['analysis']}")
        print(f"Total students : {rez['total_students']}")
        print("-" * 30)
        print("Sleep < 6 hours:")
        print(f"Students : {rez['low_sleep']['students']}")
        print(f"Average GPA : {rez['low_sleep']['avg_gpa']}")
        print("Sleep >= 6 hours:")
        print(f"Students : {rez['high_sleep']['students']}")
        print(f"Average GPA : {rez['high_sleep']['avg_gpa']}")
        print("-" * 30)
        print(f"GPA difference : {rez['gpa_difference']}")
        print("=" * 30)


class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w') as faylik:
                json.dump(self.result, faylik, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as oshibka:
            print(f"Error saving result: {oshibka}")


# --- Practice 5: Lambda / Map / Filter ---

def lambdy_i_filtry(studenty):
    print("\n" + "-" * 30)
    print("Lambda / Map / Filter")
    print("-" * 30)

    malo_spit = list(filter(lambda s: float(s['sleep_hours']) < 6, studenty))
    print(f"sleep_hours < 6 : {len(malo_spit)}")

    vse_gpa = list(map(lambda s: float(s['GPA']), studenty))
    print(f"GPA values (first 5) : {vse_gpa[:5]}")

    na_stresse = list(filter(lambda s: float(s['mental_stress_level']) > 7, studenty))
    print(f"mental_stress_level > 7 : {len(na_stresse)}")
    print("-" * 30)


# --- Main ---

faylovy_menedzher = FileManager('students.csv')
if not faylovy_menedzher.check_file():
    print('Stopping program.')
    exit()

faylovy_menedzher.create_output_folder()

zagruzchik = DataLoader('students.csv')
zagruzchik.load()
zagruzchik.preview()

analizator = DataAnalyser(zagruzchik.students)
analizator.analyse()
analizator.print_results()

sohranyalka = ResultSaver(analizator.result, 'output/result.json')
sohranyalka.save_json()

lambdy_i_filtry(zagruzchik.students)

print("\nLoading data...")
oshibochniy_fail = DataLoader("wrong_file.csv")
oshibochniy_fail.load()
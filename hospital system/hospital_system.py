import heapq
import time

# Patient Class
class Patient:
    def __init__(self, name, age, severity):
        self.name = name
        self.age = age
        self.severity = severity  # 1 = Critical, 2 = Serious, 3 = Normal
        self.arrival_time = time.time()

    def __lt__(self, other):
        # Compare severity first
        if self.severity == other.severity:
            return self.arrival_time < other.arrival_time
        return self.severity < other.severity


# Hospital Emergency System
class HospitalEmergencySystem:
    def __init__(self):
        self.queue = []

    def add_patient(self):
        name = input("Enter patient name: ")
        age = int(input("Enter age: "))

        print("\nSelect Severity Level:")
        print("1. Critical")
        print("2. Serious")
        print("3. Normal")
        severity = int(input("Enter severity (1-3): "))

        patient = Patient(name, age, severity)
        heapq.heappush(self.queue, patient)

        print(f"\n✅ Patient '{name}' added successfully!\n")

    def treat_patient(self):
        if not self.queue:
            print("\n⚠️ No patients in queue.\n")
            return

        patient = heapq.heappop(self.queue)

        print("\n🚑 Treating Patient:")
        print(f"Name: {patient.name}")
        print(f"Age: {patient.age}")
        print(f"Severity: {self.get_severity_name(patient.severity)}\n")

    def display_queue(self):
        if not self.queue:
            print("\n📭 No patients waiting.\n")
            return

        print("\n📋 Current Patient Queue:")
        sorted_queue = sorted(self.queue)

        for i, patient in enumerate(sorted_queue, start=1):
            print(f"{i}. {patient.name} | Age: {patient.age} | Severity: {self.get_severity_name(patient.severity)}")
        print()

    def get_severity_name(self, severity):
        if severity == 1:
            return "Critical"
        elif severity == 2:
            return "Serious"
        else:
            return "Normal"


# Main Menu
def main():
    system = HospitalEmergencySystem()

    while True:
        print("====== 🏥 Hospital Emergency System ======")
        print("1. Add Patient")
        print("2. Treat Patient")
        print("3. Display Queue")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            system.add_patient()
        elif choice == '2':
            system.treat_patient()
        elif choice == '3':
            system.display_queue()
        elif choice == '4':
            print("\n👋 Exiting system. Stay safe!")
            break
        else:
            print("\n❌ Invalid choice. Try again.\n")


# Run Program
if __name__ == "__main__":
    main()
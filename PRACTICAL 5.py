
print("Simple Disease Diagnosis System")

fever = input("Do you have fever? (yes/no): ")
cough = input("Do you have cough? (yes/no): ")
headache = input("Do you have headache? (yes/no): ")
cold = input("Do you have cold? (yes/no): ")

if fever == "yes" and cough == "yes" and cold == "yes":
    print("Possible Diagnosis: Flu")
elif fever == "yes" and headache == "yes":
    print("Possible Diagnosis: Viral Infection")
elif cough == "yes" and cold == "yes":
    print("Possible Diagnosis: Common Cold")
elif headache == "yes":
    print("Possible Diagnosis: Headache")
else:
    print("No common symptoms detected")

print("Please consult a doctor for proper diagnosis.")

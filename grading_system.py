def main():
    print("--- Tim-R Programming Consult: Grading Tool ---")
    try:
        score = float(input("Enter Student Score: "))
        
        if score >= 70:
            grade = "A (Distinction)"
        elif score >= 60:
            grade = "B (Upper Credit)"
        elif score >= 50:
            grade = "C (Lower Credit)"
        elif score >= 40:
            grade = "D (Pass)"
        else:
            grade = "F (Fail)"
            
        print(f"Final Evaluation: {grade}")
    except ValueError:
        print("Error: Please enter a numeric value.")

if __name__ == "__main__":
    main()

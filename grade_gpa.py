try:
    m = float(input())

    if m < 0 or m > 100:
        print("Invalid marks")
    elif m >= 85:
        print("Grade: A | GPA: 4.0")
    elif m >= 70:
        print("Grade: B | GPA: 3.0")
    elif m >= 55:
        print("Grade: C | GPA: 2.0")
    elif m >= 40:
        print("Grade: D | GPA: 1.0")
    else:
        print("Grade: F | GPA: 0.0")
except:
    print("Invalid input")

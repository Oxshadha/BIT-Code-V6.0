try:
    w, h = map(float, input().split())
    if not 1 <= w <= 300:
        print("Invalid weight")
    elif not 0.5 <= h <= 2.5:
        print("Invalid height")
    else:
        bmi = w / (h * h)
        if bmi < 18.5:
            c = "Underweight"
        elif bmi < 25:
            c = "Normal"
        elif bmi < 30:
            c = "Overweight"
        else:
            c = "Obese"
        print(f"BMI: {bmi:.2f} | Category: {c}")
except:
    print("Invalid input")

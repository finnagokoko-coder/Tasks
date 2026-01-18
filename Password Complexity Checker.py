def check_password_complexity(password):
    """
    Checks password complexity and returns a score (0-5) and feedback.
    """
    score = 0
    feedback = []
    
    if len(password) < 8:
        feedback.append("Password should be at least 8 characters")
    else:
        score += 1
    
    if not any(c.isupper() for c in password):
        feedback.append("Add uppercase letters")
    else:
        score += 1
    
    if not any(c.islower() for c in password):
        feedback.append("Add lowercase letters")
    else:
        score += 1
    
    if not any(c.isdigit() for c in password):
        feedback.append("Add numbers")
    else:
        score += 1
    
    if not any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        feedback.append("Add special characters")
    else:
        score += 1
    
    strength = ["Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong"][score]
    
    return {
        "score": score,
        "strength": strength,
        "feedback": feedback if feedback else ["Password is strong"]
    }

while True:
    password = input("Enter your password (or 'quit' to exit): ")
    if password.lower() == 'quit':
        break
    result = check_password_complexity(password)
    print(f"Strength: {result['strength']}")
    print(f"Feedback: {result['feedback']}")
    print()
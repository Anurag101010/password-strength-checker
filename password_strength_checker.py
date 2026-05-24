import re

def check_password_strength(password):

    score = 0
    feedback = []

    # Check length
    if len(password) >= 12:
        score += 2
        feedback.append("✓ Good length (12+ characters)")
    elif len(password) >= 8:
        score += 1
        feedback.append("✓ Minimum length met (8+ characters)")
    else:
        feedback.append("✗ Password is too short (minimum 8 characters)")

    # Check for uppercase letters
    if re.search(r'[A-Z]', password):
        score += 1
        feedback.append("✓ Contains uppercase letters")
    else:
        feedback.append("✗ Add uppercase letters (A-Z)")

    # Check for lowercase letters
    if re.search(r'[a-z]', password):
        score += 1
        feedback.append("✓ Contains lowercase letters")
    else:
        feedback.append("✗ Add lowercase letters (a-z)")

    # Check for digits
    if re.search(r'\d', password):
        score += 1
        feedback.append("✓ Contains numbers")
    else:
        feedback.append("✗ Add numbers (0-9)")

    # Check for special characters
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
        feedback.append("✓ Contains special characters")
    else:
        feedback.append("✗ Add special characters (!@#$%^&* etc.)")

    # Check for common patterns
    common_patterns = [
        r'(.)\1{2,}',  # Repeated characters (aaa)
        r'12345', r'qwerty', r'password', r'abc123',
        r'admin', r'letmein', r'welcome', r'monkey'
    ]

    for pattern in common_patterns:
        if re.search(pattern, password.lower()):
            score -= 1
            feedback.append("⚠ Avoid common patterns or repeated characters")
            break

    # Determine strength level
    if score >= 6:
        strength = "Very Strong 💪"
        color_code = "\033[92m"  # Green
    elif score >= 4:
        strength = "Strong ✅"
        color_code = "\033[94m"  # Blue
    elif score >= 2:
        strength = "Medium ⚠️"
        color_code = "\033[93m"  # Yellow
    else:
        strength = "Weak ❌"
        color_code = "\033[91m"  # Red

    return score, strength, feedback, color_code

def check_against_common_passwords(password):
    """
    Check if password is in common passwords list
    """
    # Common weak passwords
    common_passwords = {
        'password', '123456', '123456789', 'qwerty', 'abc123',
        'password123', 'admin', 'letmein', 'welcome', 'monkey',
        'dragon', 'master', 'sunshine', 'princess', 'football'
    }

    if password.lower() in common_passwords:
        return False, "This is a commonly used password! Choose something more unique."
    return True, "Not in common password list."


def main():

    print("\nPassword requirements:")
    print("• Minimum 8 characters (12+ recommended)")
    print("• Uppercase letters (A-Z)")
    print("• Lowercase letters (a-z)")
    print("• Numbers (0-9)")
    print("• Special characters (!@#$%^&*)")
    print("• Avoid common patterns\n")

    while True:
        print("-" * 60)
        print("Choose an option:")
        print("1. Check password strength")
        print("2. Exit")

        try:
            choice = input("\nEnter choice (1 or 2): ").strip()

            if choice == '2':
                print("\n✅ Goodbye! Stay secure! 👋")
                break

            if choice == '1':
                # Get password from user (visible typing)
                password = input("\n📝 Enter password to check: ")

                # Validate password
                if not password:
                    print("⚠️ Password cannot be empty!\n")
                    continue

                print("\n⏳ Analyzing password strength...")

                # Check against common passwords
                is_unique, common_msg = check_against_common_passwords(password)
                if not is_unique:
                    print(f"\n⚠️ {common_msg}")

                # Get strength analysis
                score, strength, feedback, color_code = check_password_strength(password)

                # Display results
                print("\n" + "=" * 60)
                print("📊 PASSWORD STRENGTH REPORT 📊".center(60))
                print("=" * 60)

                print(f"\n{color_code}Strength: {strength}\033[0m")
                print(f"Score: {score}/7\n")

                print("📋 Detailed Feedback:")
                for item in feedback:
                    print(f"  {item}")

                # Security tips
                if score < 4:
                    print("\n💡 Tips to improve:")
                    if len(password) < 12:
                        print("  • Make your password longer (12+ characters)")
                    if not re.search(r'[A-Z]', password):
                        print("  • Add uppercase letters (A-Z)")
                    if not re.search(r'[a-z]', password):
                        print("  • Add lowercase letters (a-z)")
                    if not re.search(r'\d', password):
                        print("  • Add numbers (0-9)")
                    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
                        print("  • Add special characters (!@#$%^&*)")

                # Ask if user wants to check another
                again = input("\n🔄 Check another password? (yes/no): ").lower().strip()
                if again not in ['yes', 'y']:
                    print("\n✅ Thank you for using Password Strength Checker! 🔒")
                    print("   Remember: Use unique, long passwords for each account!")
                    break

            else:
                print("❌ Invalid choice! Please enter 1 or 2")

        except KeyboardInterrupt:
            print("\n\n⚠️ Exiting... Stay secure! 👋")
            break
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")
            print("Please try again.\n")


if __name__ == "__main__":
    main()
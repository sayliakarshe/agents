# input aabbcc
# should change the repeated characters to a single character, so the output should be dadbdc
# output 3 becasue we need to change 3 characters to make the password valid
# input aaa output must be 1 if the characters are the same, we can change one of them to make it valid, so the output should be 1
# cover all test cases
def min_changes_to_valid_password(password):
    if not password:
        return 0

    changes = 0
    i = 0

    while i < len(password):
        run_length = 1
        while i + run_length < len(password) and password[i + run_length] == password[i]:
            run_length += 1
        changes += run_length // 2
        i += run_length
    return changes


if __name__ == "__main__":
    password = input("Enter a password: ")
    result = min_changes_to_valid_password(password)
    print(result)

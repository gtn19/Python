def palindrome(s):
    i = 0
    while i < int(len(s) / 2):
        if s[i] == s[len(s) - 1 - i]:
            i += 1
        else:
            print("Le caractère", s[i], "n'est pas le même que le caractère", s[len(s) - 1 - i])
            print("La chaîne n'est pas un palindrome.")
            break
    else:
        print("La chaîne est un palindrome.")

palindrome("kayak")
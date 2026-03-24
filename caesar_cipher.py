while True:

    print('Welcome to my Caesar Cipher!')

    choice = input('Would you want to encode or decode? ').lower()

    if choice != 'encode' and choice != 'decode':
        print('WARNING: Invalid choice | Please select encode or decode!')

    else:
        message = input('What message would you like to encode or decode? ').lower()
        shift = int(input('Please select a shift number: '))

        result = ""

        for letter in message:
            if letter == ' ' or not letter.isalpha():
                result = result + letter
            else:
                if choice == 'decode':
                    result = result + chr(ord(letter) - shift)
                if choice == 'encode':
                    result = result + chr(ord(letter) + shift)

        if choice == 'encode':
            print(f'Your encoded message is {result}')

        elif choice == 'decode':
            print(f'Your decoded message is {result}')

    again = input('Would you like to go again? yes or no: ')
    if again.lower() == 'no':
        break
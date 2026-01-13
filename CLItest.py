command = input().strip() # remove leading and trailing whitespace
parts = command.split()

match parts:
    # math operations: exactly 3 parts
    case [( "add" | "subtract" | "divide") as op, x_str, y_str]:
        # convert safely
        try:
            x = int(x_str)
            y = int(y_str)
        except ValueError:
            print("Numbers must be integers")
        else:
            match [op, x, y]:
                case ["add", x, y] if x + y > 0:
                    print(x + y)
                case ["add", x, y]:
                    print("Sum is not positive")

                case ["subtract", x, y]:
                    print(x - y)

                case ["divide", x, y] if y != 0 and x % y == 0:
                    print(x // y)  # integer result
                case ["divide", _, 0]:
                    print("Cannot divide by zero")
                case ["divide", x, y]:
                    print("Result is not an integer")

    case ["login", "admin", "secret"]:
        print("Welcome admin")

    case ["login", "guest", "1234"]:
        print("Welcome guest")

    case _:
        print("Unknown command or wrong format")


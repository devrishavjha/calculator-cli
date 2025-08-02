import  argparse
def add(x,y):
    return x+y
def sub(x , y):
    return x - y
def multiply(x,y):
    return x*y
def divide(x,y):
    if y==0:
        return "cannot be divided by 0"
    return x/y
def main():
    parser=argparse.ArgumentParser(description="cal cli")
    parser.add_argument("operation",choices=["add","sub","multiply","divide"],help="Operation to perform: add, sub, mul, div")
    parser.add_argument("x",type=float,help="first number")
    parser.add_argument("y",type=float,help="second number")
    args=parser.parse_args()
    if args.operation == "add":
        result = add(args.x, args.y)
    elif args.operation == "sub":
        result = sub(args.x, args.y)
    elif args.operation == "multiply":
        result = multiply(args.x, args.y)
    elif args.operation == "divide":
        result = divide(args.x, args.y)
    
    print(f"Result: {result}")
if __name__ == "__main__":
    main()
